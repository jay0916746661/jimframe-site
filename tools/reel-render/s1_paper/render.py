#!/usr/bin/env python3
"""S1 紙卡故事動畫渲染主程式。

讀取集數 JSON，逐格渲染 1080×1920、30fps，支援 --start / --end 分段並行，
再用 ffmpeg 串接並混音（原片配音或 voice.wav + sfx.py 合成音效），
輸出 CRF 20、最高 5 Mbps 的 MP4。

常用指令：
  1. 分段渲染 raw（適合 2 核心平行）：
     python3 render.py ep.json --start 0 --end 382 --raw-out part1.raw
     python3 render.py ep.json --start 382 --end 765 --raw-out part2.raw
     python3 render.py ep.json --mux part1.raw part2.raw --out final.mp4

  2. 本機單指令渲染（內建 2 行程平行）：
     python3 render.py ep.json --out final.mp4 --workers 2

  3. 輸出各場景驗收截圖（含可選安全區參考線）：
     python3 render.py ep.json --screenshots /tmp/shots --safe-overlay
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw

# 確保不論從哪個目錄執行都能匯入同層模組
SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from scenes import (  # noqa: E402
    DEFAULT_PALETTE,
    H,
    SAFE_BOTTOM,
    SAFE_RIGHT,
    SAFE_TOP,
    SCENE_REGISTRY,
    W,
    draw_chrome,
    draw_credit,
    draw_subtitle,
    eio,
    is_light_color,
    lerp,
    parse_color,
)
from sfx import generate_sfx  # noqa: E402

FPS = 30


def build_palette(ep: dict[str, Any]) -> dict[str, tuple[int, int, int]]:
    pal = dict(DEFAULT_PALETTE)
    for k, v in ep.get("palette", {}).items():
        pal[k] = parse_color(v, pal)
    return pal


def format_credit(photo_meta: dict[str, Any]) -> str:
    if photo_meta.get("credit"):
        return str(photo_meta["credit"])
    author = photo_meta.get("author", "佚名")
    title = photo_meta.get("title", "")
    year = photo_meta.get("year", "")
    lic = photo_meta.get("license", "")
    mid = f"{title}, {year}" if title and year else (title or year)
    parts = [p for p in (f"照片：{author}", mid, lic) if p]
    return "｜".join(parts)


def build_context(ep: dict[str, Any], photos_dir: Path) -> dict[str, Any]:
    pal = build_palette(ep)
    return {
        "episode": ep,
        "palette": pal,
        "photos": ep.get("photos", {}),
        "photos_dir": photos_dir,
    }


def render_frame(t: float, ctx: dict[str, Any]) -> Image.Image:
    ep = ctx["episode"]
    pal = ctx["palette"]
    starts: list[float] = [float(x) for x in ep["T"]["starts"]]
    dur: float = float(ep["T"]["duration"])
    scenes: list[dict[str, Any]] = ep["scenes"]
    lines: list[dict[str, Any]] = ep["lines"]

    t = min(max(0.0, t), dur - 0.001)
    idx = max(k for k in range(len(starts)) if starts[k] <= t)
    sc = scenes[idx]
    fn = SCENE_REGISTRY[sc["type"]]
    params = sc.get("params", {})
    lt = t - starts[idx]
    base = fn(lt, params, ctx)

    # 圓形擴散轉場（0.4s）
    if idx > 0 and lt < 0.4:
        prev_sc = scenes[idx - 1]
        prev_fn = SCENE_REGISTRY[prev_sc["type"]]
        prev_lt = (starts[idx] - 0.001) - starts[idx - 1]
        prev = prev_fn(prev_lt, prev_sc.get("params", {}), ctx)
        p = eio(lt / 0.4)
        r = int(lerp(0, 1400, p))
        mask = Image.new("L", (W, H), 0)
        ImageDraw.Draw(mask).ellipse((540 - r, 960 - r, 540 + r, 960 + r), fill=255)
        prev.paste(base, (0, 0), mask)
        base = prev

    bg_col = parse_color(params.get("bg", "OR"), pal)
    light = bool(params["light"]) if "light" in params else is_light_color(bg_col)

    draw_chrome(base, ep.get("tag", ""), ep.get("channel", "Social Dance 101"), light)
    draw_subtitle(base, lines[idx], lt, light, pal)

    photo_key = params.get("photo")
    if photo_key and photo_key in ctx["photos"]:
        draw_credit(base, format_credit(ctx["photos"][photo_key]), light)

    return base.convert("RGB")


def render_raw_segment(
    ep: dict[str, Any], start_frame: int, end_frame: int, raw_out: Path, photos_dir: Path
) -> None:
    ctx = build_context(ep, photos_dir)
    raw_out.parent.mkdir(parents=True, exist_ok=True)
    with open(raw_out, "wb") as f:
        for n in range(start_frame, end_frame):
            f.write(render_frame(n / FPS, ctx).tobytes())


def resolve_audio_path(ep: dict[str, Any], audio_override: str | None) -> Path:
    if audio_override:
        return Path(audio_override).resolve()
    raw_audio = ep.get("audio", "")
    p = Path(raw_audio)
    if p.is_absolute() and p.exists():
        return p
    cand = REPO_ROOT / raw_audio
    if cand.exists():
        return cand
    raise FileNotFoundError(f"找不到音訊來源：{raw_audio}（可用 --audio-override 指定本機路徑）")


def mux_raw_to_mp4(
    ep: dict[str, Any],
    raw_files: list[Path],
    out_mp4: Path,
    audio_override: str | None = None,
    sfx_gain: float = 0.55,
) -> None:
    dur = float(ep["T"]["duration"])
    audio_src = resolve_audio_path(ep, audio_override)
    out_mp4.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="s1_mux_") as td:
        tdir = Path(td)
        voice_wav = tdir / "voice.wav"
        sfx_wav = tdir / "sfx.wav"
        mix_wav = tdir / "mix.wav"
        full_raw = tdir / "full.raw"

        # 1. 抽出單聲道 48kHz 配音
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-i", str(audio_src), "-vn", "-ac", "1", "-ar", "48000", str(voice_wav)],
            check=True,
        )

        # 2. 合成音效
        generate_sfx(ep, sfx_wav)

        # 3. 混音（音效 0.55 倍 + loudnorm=-14 LUFS / TP=-1.5）
        filter_complex = (
            f"[1:a]volume={sfx_gain}[sx];"
            f"[0:a][sx]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,"
            f"loudnorm=I=-14:TP=-1.5:LRA=11[aout]"
        )
        subprocess.run(
            [
                "ffmpeg", "-v", "error", "-y",
                "-i", str(voice_wav),
                "-i", str(sfx_wav),
                "-filter_complex", filter_complex,
                "-map", "[aout]",
                "-t", f"{dur:.3f}",
                "-ac", "1", "-ar", "48000",
                str(mix_wav),
            ],
            check=True,
        )

        # 4. 串接 raw segments
        if len(raw_files) == 1:
            raw_input = raw_files[0]
        else:
            with open(full_raw, "wb") as fout:
                for rf in raw_files:
                    with open(rf, "rb") as fin:
                        while chunk := fin.read(8 * 1024 * 1024):
                            fout.write(chunk)
            raw_input = full_raw

        # 5. 壓製 1080x1920 30fps CRF 20 / maxrate 5M MP4
        subprocess.run(
            [
                "ffmpeg", "-v", "error", "-y",
                "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                "-i", str(raw_input),
                "-i", str(mix_wav),
                "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                "-maxrate", "5M", "-bufsize", "10M",
                "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k",
                "-movflags", "+faststart",
                "-shortest",
                str(out_mp4),
            ],
            check=True,
        )


def dump_screenshots(
    ep: dict[str, Any], out_dir: Path, photos_dir: Path, safe_overlay: bool = False
) -> Path:
    ctx = build_context(ep, photos_dir)
    starts: list[float] = [float(x) for x in ep["T"]["starts"]]
    dur: float = float(ep["T"]["duration"])
    out_dir.mkdir(parents=True, exist_ok=True)
    thumbs: list[Image.Image] = []

    for i, t0 in enumerate(starts):
        t1 = starts[i + 1] if i + 1 < len(starts) else dur
        # 取每個場景動畫完成後的中後段（起點 + 60% 區間）
        tm = min(t1 - 0.15, t0 + max(0.8, (t1 - t0) * 0.65))
        im = render_frame(tm, ctx)
        if safe_overlay:
            d = ImageDraw.Draw(im)
            d.line((0, SAFE_TOP, W, SAFE_TOP), fill=(0, 255, 120), width=4)
            d.line((0, SAFE_BOTTOM, W, SAFE_BOTTOM), fill=(0, 255, 120), width=4)
            d.line((SAFE_RIGHT, 0, SAFE_RIGHT, H), fill=(255, 80, 80), width=4)
        p = out_dir / f"scene_{i:02d}.jpg"
        im.save(p, quality=88)
        thumbs.append(im.resize((270, 480), Image.LANCZOS))

    cols = 5
    rows = (len(thumbs) + cols - 1) // cols
    grid = Image.new("RGB", (cols * 270, rows * 480), (16, 16, 20))
    for i, th in enumerate(thumbs):
        r, c = divmod(i, cols)
        grid.paste(th, (c * 270, r * 480))
    grid_path = out_dir / "contact_sheet.jpg"
    grid.save(grid_path, quality=90)
    return grid_path


def main() -> None:
    ap = argparse.ArgumentParser(description="Render S1 paper story animation from episode JSON.")
    ap.add_argument("episode", help="Path to episode JSON")
    ap.add_argument("--start", type=int, default=None, help="Start frame (inclusive)")
    ap.add_argument("--end", type=int, default=None, help="End frame (exclusive)")
    ap.add_argument("--raw-out", help="Output raw rgb24 file for segment mode")
    ap.add_argument("--mux", nargs="+", help="Raw rgb24 segment files to mux into MP4")
    ap.add_argument("--out", help="Output MP4 path")
    ap.add_argument("--workers", type=int, default=2, help="Parallel worker count for all-in-one mode")
    ap.add_argument("--photos-dir", default=str(SCRIPT_DIR / "photos"), help="Directory containing photo files")
    ap.add_argument("--audio-override", default=None, help="Override audio source path (mp4 or wav)")
    ap.add_argument("--screenshots", default=None, help="Dump per-scene screenshots & contact sheet to dir")
    ap.add_argument("--safe-overlay", action="store_true", help="Draw safe-zone guide lines on screenshots")
    args = ap.parse_args()

    ep_path = Path(args.episode).resolve()
    ep = json.loads(ep_path.read_text(encoding="utf-8"))
    photos_dir = Path(args.photos_dir).resolve()
    total_frames = int(round(float(ep["T"]["duration"]) * FPS))

    if args.screenshots:
        grid = dump_screenshots(ep, Path(args.screenshots), photos_dir, safe_overlay=args.safe_overlay)
        print(f"Saved screenshots and contact sheet: {grid}")
        return

    if args.raw_out:
        s = 0 if args.start is None else args.start
        e = total_frames if args.end is None else min(args.end, total_frames)
        print(f"Rendering frames [{s}, {e}) / {total_frames} -> {args.raw_out}", flush=True)
        render_raw_segment(ep, s, e, Path(args.raw_out), photos_dir)
        return

    if args.mux:
        if not args.out:
            ap.error("--out is required with --mux")
        mux_raw_to_mp4(ep, [Path(p) for p in args.mux], Path(args.out), audio_override=args.audio_override)
        print(f"Muxed -> {args.out}")
        return

    if not args.out:
        ap.error("Specify --out, --raw-out, or --screenshots")

    # All-in-one parallel mode
    workers = max(1, args.workers)
    with tempfile.TemporaryDirectory(prefix="s1_render_") as td:
        tdir = Path(td)
        if workers == 1:
            raw_p = tdir / "part0.raw"
            render_raw_segment(ep, 0, total_frames, raw_p, photos_dir)
            parts = [raw_p]
        else:
            procs = []
            parts = []
            step = (total_frames + workers - 1) // workers
            for i in range(workers):
                s = i * step
                e = min(total_frames, (i + 1) * step)
                if s >= e:
                    continue
                rp = tdir / f"part{i}.raw"
                parts.append(rp)
                cmd = [
                    sys.executable,
                    str(Path(__file__).resolve()),
                    str(ep_path),
                    "--start", str(s),
                    "--end", str(e),
                    "--raw-out", str(rp),
                    "--photos-dir", str(photos_dir),
                ]
                procs.append(subprocess.Popen(cmd))
            for p in procs:
                rc = p.wait()
                if rc != 0:
                    sys.exit(rc)
        mux_raw_to_mp4(ep, parts, Path(args.out), audio_override=args.audio_override)
        size_mb = Path(args.out).stat().st_size / (1024 * 1024)
        print(f"Rendered -> {args.out} ({size_mb:.2f} MB)")


if __name__ == "__main__":
    main()
