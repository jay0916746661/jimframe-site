#!/usr/bin/env python3
"""個人攝影專用 S1 Trial Reels 快速批次產片腳本（A / B / C 三版）。

呼叫 drafts/s1-paper/video_card.py 與 S1 紙卡引擎（reference_b2_05_render.py），
讀取一份 JSON 設定檔（同一段實拍 .mp4 或照片素材＋A/B/C 三版 20 秒內 4 幕腳本、
大字、英文書寫體副標與配音檔），一次產出 A / B / C 三支高畫質 9:16 試驗片。

畫質與抗 IG 二壓規格（鎖定）：
  - 視訊：1080x1920 30fps，libx264 -preset slow -crf 18 -maxrate 8M -bufsize 16M -pix_fmt yuv420p
  - 音訊：48kHz AAC 192k，loudnorm=I=-14:TP=-2.0:LRA=11
  - 字幕：中文字幕寬度預設 860px（避開 IG 右側互動按鈕）

用法：
  # 正式批次產出 A / B / C 三支
  python3 drafts/s1-photo-trial/build_abc.py drafts/s1-photo-trial/sample_nyt_ps2027.json

  # 只驗證設定檔與檢查環境（不渲染）
  python3 drafts/s1-photo-trial/build_abc.py drafts/s1-photo-trial/sample_nyt_ps2027.json --dry-run

  # 1 秒煙霧測試（無實拍檔時可加 --synthetic-media 自動產生測試素材）
  python3 drafts/s1-photo-trial/build_abc.py drafts/s1-photo-trial/sample_nyt_ps2027.json --smoke 1.0 --synthetic-media
"""

from __future__ import annotations

import argparse
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
from PIL import Image, ImageDraw

# 載入 S1 引擎與影片紙卡模組
_THIS_DIR = Path(__file__).resolve().parent
_S1_PAPER_DIR = _THIS_DIR.parent / "s1-paper"
if str(_S1_PAPER_DIR) not in sys.path:
    sys.path.insert(0, str(_S1_PAPER_DIR))

from reference_b2_05_render import (  # noqa: E402
    BLK,
    CO,
    FPS,
    GD,
    H,
    IK,
    IT,
    NV,
    OR,
    PA,
    PU,
    SANS,
    SER,
    TL,
    TL_,
    W,
    WH,
    back,
    disc,
    eio,
    eo,
    font,
    lerp,
    place,
    pr,
    reveal,
    solid,
    stamp,
    vinyl,
    wrap,
)
from video_card import VideoCard, make_pcard, video_credit_line  # noqa: E402

# ---------- 常數與色彩表 ----------

SR = 48000
DEFAULT_SUBTITLE_MAX_W = 860
MAX_TRIAL_DURATION = 20.0
VIDEO_EXTS = {".mp4", ".mov", ".m4v", ".mkv", ".webm"}
IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp"}

PALETTE: Dict[str, Tuple[int, int, int]] = {
    "OR": OR,
    "NV": NV,
    "TL": TL,
    "CO": CO,
    "IK": IK,
    "PU": PU,
    "PA": PA,
    "WH": WH,
    "GD": GD,
}

DEFAULT_SCENE_THEMES = [
    ("OR", "NV", True),
    ("NV", "TL", False),
    ("TL", "NV", False),
    ("IK", "CO", False),
]

# 鎖定的抗 IG 二壓輸出參數
FFMPEG_VIDEO_ARGS = [
    "-c:v", "libx264",
    "-preset", "slow",
    "-crf", "18",
    "-maxrate", "8M",
    "-bufsize", "16M",
    "-pix_fmt", "yuv420p",
    "-movflags", "+faststart",
]
LOUDNORM_FILTER = "loudnorm=I=-14:TP=-2.0:LRA=11"
FFMPEG_AUDIO_ARGS = ["-ar", str(SR), "-c:a", "aac", "-b:a", "192k"]


def parse_color(val: Any, fallback: Tuple[int, int, int]) -> Tuple[int, int, int]:
    """支援 S1 色票名（OR/NV/TL/CO/IK/PU/PA/WH/GD）、#RRGGBB 或 [R,G,B]。"""
    if val is None:
        return fallback
    if isinstance(val, str):
        key = val.strip().upper()
        if key in PALETTE:
            return PALETTE[key]
        if key.startswith("#") and len(key) == 7:
            return (int(key[1:3], 16), int(key[3:5], 16), int(key[5:7], 16))
        raise ValueError(f"不支援的顏色值：{val!r}")
    if isinstance(val, (list, tuple)) and len(val) == 3:
        return (int(val[0]), int(val[1]), int(val[2]))
    raise ValueError(f"不支援的顏色格式：{val!r}")


# ---------- 照片紙卡封裝（與 VideoCard 同 API） ----------

class PhotoCard:
    """靜態照片紙卡：套用與 VideoCard 完全相同的 S1 米白紙邊＋柔陰影＋進場曲線。"""

    def __init__(
        self,
        source: str,
        height: int = 580,
        *,
        margin: int = 18,
        circle: bool = False,
        max_w: Optional[int] = 860,
        paper_col: Tuple[int, int, int] = PA,
    ) -> None:
        path = os.path.abspath(source)
        if not os.path.isfile(path):
            raise FileNotFoundError(f"找不到照片檔：{path}")
        with Image.open(path) as im:
            self._card = make_pcard(
                im,
                h=height,
                m=margin,
                circle=circle,
                paper_col=paper_col,
                max_w=max_w,
            )

    def place_on(
        self,
        base: Image.Image,
        lt: float,
        cx: float,
        cy: float,
        *,
        enter: str = "drop",
        enter_start: float = 0.0,
        enter_dur: float = 0.5,
        rot: float = 0.0,
        sc: float = 1.0,
        al: float = 1.0,
        loop: bool = False,
        clip_offset: float = 0.0,
    ) -> None:
        del loop, clip_offset
        if lt < enter_start:
            return
        p = pr(lt, enter_start, enter_start + enter_dur) if enter_dur > 0 else 1.0
        eb = back(p)
        x, y, s = cx, cy, sc
        if enter == "drop":
            y = lerp(-500.0, cy, eb)
        elif enter == "left":
            x = lerp(-500.0, cx, eb)
        elif enter == "right":
            x = lerp(1580.0, cx, eb)
        elif enter == "pop":
            s = sc * max(0.0, eb)
        elif enter == "none":
            pass
        else:
            raise ValueError(f"不支援的 enter 模式：{enter!r}")
        place(base, self._card, x, y, s, rot, al)


# ---------- S1 音效合成（依 reference_sfx.py 演算法參數化） ----------

def _lp(x: np.ndarray, a: float) -> np.ndarray:
    y = np.zeros_like(x)
    v = 0.0
    for k in range(len(x)):
        v += a * (x[k] - v)
        y[k] = v
    return y


def _env(n: int, att: float, dec: float) -> np.ndarray:
    t = np.arange(n) / SR
    return np.minimum(1.0, t / att) * np.exp(-np.maximum(0.0, t - att) / dec)


def _sfx_whoosh(rng: np.random.Generator, d: float = 0.42) -> np.ndarray:
    n = int(d * SR)
    x = rng.standard_normal(n)
    t = np.linspace(0.0, 1.0, n)
    a = 0.02 + 0.25 * np.sin(np.pi * t) ** 2
    y = np.zeros(n)
    v1 = v2 = 0.0
    for k in range(n):
        v1 += a[k] * (x[k] - v1)
        v2 += a[k] * 0.3 * (x[k] - v2)
        y[k] = v1 - v2
    return y * np.sin(np.pi * t) ** 1.5 * 3.0


def _sfx_thud(rng: np.random.Generator) -> np.ndarray:
    n = int(0.55 * SR)
    t = np.arange(n) / SR
    return (
        np.sin(2 * np.pi * (55 + 60 * np.exp(-t * 20)) * t) * _env(n, 0.003, 0.18)
        + _lp(rng.standard_normal(n), 0.08) * _env(n, 0.001, 0.03) * 3.0
    )


def _sfx_pop() -> np.ndarray:
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    f = 900 * np.exp(-t * 30) + 300
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.002, 0.04)


def _sfx_tick(rng: np.random.Generator) -> np.ndarray:
    n = int(0.03 * SR)
    return rng.standard_normal(n) * _env(n, 0.0005, 0.004) * 0.8


def _sfx_clap(rng: np.random.Generator) -> np.ndarray:
    n = int(0.22 * SR)
    return _lp(rng.standard_normal(n), 0.5) * _env(n, 0.001, 0.06) * 2.0


def build_sfx_wav(scenes: List[Dict[str, Any]], duration: float, out_wav: Path, seed: int = 7) -> None:
    """依各幕時間點合成 48kHz mono S1 轉場與強調音效。"""
    total = max(1, int(round(duration * SR)))
    buf = np.zeros(total, dtype=np.float64)
    rng = np.random.default_rng(seed)

    def add(t_sec: float, sig: np.ndarray, gain: float) -> None:
        idx = int(max(0.0, t_sec) * SR)
        if idx >= total:
            return
        chunk = sig[: total - idx]
        buf[idx : idx + len(chunk)] += chunk * gain

    for i, sc in enumerate(scenes):
        ts = float(sc["start"])
        if ts >= duration:
            break
        if i > 0:
            add(max(0.0, ts - 0.05), _sfx_whoosh(rng), 0.45)
        kind = (sc.get("sfx") or ("thud" if i == 0 else "pop")).lower()
        if kind == "thud":
            add(ts + 0.15, _sfx_thud(rng), 0.9)
        elif kind == "pop":
            add(ts + 0.12, _sfx_pop(), 0.6)
        elif kind == "tick":
            for k in range(4):
                add(ts + 0.15 + k * 0.08, _sfx_tick(rng), 0.5)
        elif kind == "clap":
            add(ts + 0.2, _sfx_clap(rng), 0.55)
        elif kind == "none":
            pass

    peak = float(np.max(np.abs(buf)))
    if peak > 1e-6:
        buf = buf / peak * 0.75

    pcm = np.clip(buf * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())


# ---------- 頂欄與字幕（預設中文字幕寬 860px 避開 IG 右側按鈕） ----------

def draw_chrome(base: Image.Image, left_txt: str, right_txt: str, light: bool) -> None:
    col = (30, 26, 22, 220) if light else (255, 255, 255, 215)
    d = ImageDraw.Draw(base)
    f = font(SANS, 28)
    if left_txt:
        d.text((56, 104), left_txt, font=f, fill=col)
    if right_txt:
        rw = d.textlength(right_txt, font=f)
        d.text((W - 56 - rw, 104), right_txt, font=f, fill=col)
    d.line((56, 150, W - 56, 150), fill=col[:3] + (90,), width=2)


def draw_subtitle(
    base: Image.Image,
    zh: str,
    en: str,
    highlights: List[str],
    lt: float,
    light: bool,
    max_w: int = DEFAULT_SUBTITLE_MAX_W,
) -> None:
    p = eo(pr(lt, 0.0, 0.35))
    if p <= 0 or (not zh and not en):
        return

    lay = Image.new("RGBA", (W, 360), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    main_col = IK if light else WH
    hl_col = (150, 30, 10) if light else GD
    st = 0 if light else 3

    y = 0
    if zh:
        f = font(SANS, 54)
        mark = [False] * len(zh)
        for h in highlights:
            if not h:
                continue
            k = zh.find(h)
            if k >= 0:
                for j in range(k, k + len(h)):
                    mark[j] = True
        pos = 0
        for line in wrap(zh, f, max_w, d):
            x = (W - d.textlength(line, font=f)) / 2
            for ch in line:
                c = hl_col if mark[pos] else main_col
                d.text((x, y), ch, font=f, fill=c, stroke_width=st, stroke_fill=(0, 0, 0, 200))
                x += d.textlength(ch, font=f)
                pos += 1
            y += 74

    if en:
        fe = font(IT, 32)
        ec = (50, 40, 30) if light else (235, 230, 222)
        words = en.split(" ")
        cur = ""
        lines: List[str] = []
        for w_ in words:
            cand = (cur + " " + w_).strip()
            if d.textlength(cand, font=fe) > max_w and cur:
                lines.append(cur)
                cur = w_
            else:
                cur = cand
        if cur:
            lines.append(cur)
        for line in lines:
            x = (W - d.textlength(line, font=fe)) / 2
            d.text(
                (x, y + 8),
                line,
                font=fe,
                fill=ec,
                stroke_width=0 if light else 2,
                stroke_fill=(0, 0, 0, 150),
            )
            y += 42

    alpha = lay.getchannel("A").point(lambda v: int(v * p))
    lay.putalpha(alpha)
    base.alpha_composite(lay, (0, int(1410 + 22 * (1.0 - p))))


def draw_fitted_headline(
    base: Image.Image,
    text: str,
    cx: float,
    cy: float,
    lt: float,
    *,
    font_path: str,
    size: int,
    fill: Tuple[int, int, int],
    stroke: int,
    stroke_fill: Tuple[int, int, int],
    style: str = "pop",
    stamp_col: Tuple[int, int, int] = CO,
    max_w: int = 920,
) -> None:
    """繪製大字（自動縮放防超寬，支援 pop / stamp 進場）。"""
    if not text:
        return
    if style == "stamp":
        p = pr(lt, 0.25, 0.60)
        sh = math.sin(lt * 75) * 12 * max(0.0, 1.0 - pr(lt, 0.60, 0.95)) if lt > 0.60 else 0.0
        stamp(base, cx + sh, cy, text, p, col=stamp_col, size=size)
        return

    cur_size = size
    while cur_size > 48:
        layer = TL_(text, font_path, cur_size, fill, stroke, stroke_fill)
        if layer.width <= max_w:
            break
        cur_size = int(cur_size * 0.88)
    layer = TL_(text, font_path, cur_size, fill, stroke, stroke_fill)
    st = eo(pr(lt, 0.18, 0.55))
    if st > 0:
        place(base, layer, cx, cy, lerp(1.35, 1.0, st), 0.0, min(1.0, st * 2.0))


# ---------- 媒體載入與煙霧合成素材 ----------

def resolve_path(raw: Optional[str], base_dir: Path) -> Optional[Path]:
    if not raw:
        return None
    p = Path(raw).expanduser()
    if p.is_absolute():
        return p
    return (base_dir / p).resolve()


def create_synthetic_media(tmp_dir: Path, duration: float = 6.0) -> Tuple[Path, Path]:
    """煙霧測試專用：用 ffmpeg 產生 1080x1920 實拍替代 .mp4 與 48kHz 配音替代 .wav。"""
    mp4 = tmp_dir / "synthetic_clip.mp4"
    wav = tmp_dir / "synthetic_voice.wav"
    subprocess.run(
        [
            "ffmpeg", "-v", "error", "-y",
            "-f", "lavfi", "-i", f"testsrc2=size=1280x720:rate={FPS}:duration={duration}",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "ultrafast",
            str(mp4),
        ],
        check=True,
    )
    subprocess.run(
        [
            "ffmpeg", "-v", "error", "-y",
            "-f", "lavfi", "-i", f"sine=frequency=440:sample_rate={SR}:duration={duration}",
            "-af", "volume=-18dB",
            "-ac", "1", "-ar", str(SR),
            str(wav),
        ],
        check=True,
    )
    return mp4, wav


def load_card(
    media_cfg: Dict[str, Any],
    base_dir: Path,
    *,
    synthetic_mp4: Optional[Path] = None,
    cache: Optional[Dict[Tuple[Any, ...], Any]] = None,
) -> Any:
    """依媒體類型回傳 VideoCard 或 PhotoCard（同參數會跨版重用）。"""
    raw_path = media_cfg.get("path")
    resolved = resolve_path(raw_path, base_dir)
    if (resolved is None or not resolved.exists()) and synthetic_mp4 is not None:
        resolved = synthetic_mp4
    if resolved is None or not resolved.exists():
        raise FileNotFoundError(f"找不到素材檔案：{resolved or raw_path}")

    ext = resolved.suffix.lower()
    mtype = (media_cfg.get("type") or ("video" if ext in VIDEO_EXTS else "photo")).lower()
    height = int(media_cfg.get("height", 580))
    max_w = media_cfg.get("max_w", 860)
    max_w = int(max_w) if max_w is not None else None
    margin = int(media_cfg.get("margin", 18))
    circle = bool(media_cfg.get("circle", False))
    start = float(media_cfg.get("start", 0.0))
    duration = media_cfg.get("duration")
    duration = float(duration) if duration is not None else None

    key = (str(resolved), mtype, height, max_w, margin, circle, start, duration)
    if cache is not None and key in cache:
        return cache[key]

    if mtype == "video":
        card: Any = VideoCard(
            str(resolved),
            height=height,
            start=start,
            duration=duration,
            fps=FPS,
            margin=margin,
            circle=circle,
            max_w=max_w,
        )
    elif mtype == "photo":
        card = PhotoCard(
            str(resolved),
            height=height,
            margin=margin,
            circle=circle,
            max_w=max_w,
        )
    else:
        raise ValueError(f"不支援的媒體類型：{mtype!r}（僅支援 video / photo）")

    if cache is not None:
        cache[key] = card
    return card


# ---------- 單一版本渲染 ----------

def render_scene_frame(
    sc: Dict[str, Any],
    idx: int,
    lt: float,
    card: Any,
) -> Image.Image:
    def_bg, def_circ, def_light = DEFAULT_SCENE_THEMES[idx % len(DEFAULT_SCENE_THEMES)]
    bg = parse_color(sc.get("bg"), PALETTE[def_bg])
    circ = parse_color(sc.get("circle"), PALETTE[def_circ])
    light = bool(sc.get("light", def_light))

    base = solid(bg)
    p_bg = back(pr(lt, 0.0, 0.45))
    bg_shape = (sc.get("bg_shape") or ("vinyl" if idx % 2 == 0 else "disc")).lower()
    if bg_shape == "vinyl":
        vinyl(base, 540, 720, int(420 * p_bg), circ, bg)
    elif bg_shape == "disc":
        disc(base, 540, 720, int(lerp(0, 480, eo(pr(lt, 0.0, 0.45)))), circ)

    has_media = card is not None and bool(sc.get("show_media", True))
    if has_media:
        card.place_on(
            base,
            lt,
            cx=float(sc.get("media_cx", 540)),
            cy=float(sc.get("media_cy", 660)),
            enter=str(sc.get("media_enter", ["drop", "left", "right", "pop"][idx % 4])),
            enter_start=float(sc.get("media_enter_start", 0.05)),
            enter_dur=float(sc.get("media_enter_dur", 0.48)),
            rot=float(sc.get("media_rot", [-4, 3, -3, 2][idx % 4])),
            sc=float(sc.get("media_scale", 1.0)),
            loop=bool(sc.get("media_loop", True)),
        )

    headline = str(sc.get("headline") or "")
    en_sub = str(sc.get("en_sub") or "")
    hl_cy = float(sc.get("headline_cy", 1075 if has_media else 760))
    sub_cy = float(sc.get("en_sub_cy", 1215 if has_media else 940))

    hl_fill = parse_color(sc.get("headline_color"), IK if light else WH)
    hl_font = SER if (sc.get("headline_font") == "serif") else BLK
    hl_size = int(sc.get("headline_size", 118 if has_media else 168))
    draw_fitted_headline(
        base,
        headline,
        540,
        hl_cy,
        lt,
        font_path=hl_font,
        size=hl_size,
        fill=hl_fill,
        stroke=0 if light else 4,
        stroke_fill=NV,
        style=str(sc.get("headline_style", "pop")),
        stamp_col=parse_color(sc.get("stamp_color"), CO),
    )

    if en_sub:
        sub_col = parse_color(sc.get("en_sub_color"), NV if light else GD)
        sub_layer = TL_(en_sub, IT, int(sc.get("en_sub_size", 54)), sub_col, 0 if light else 2, IK)
        reveal(base, sub_layer, 540, sub_cy, eio(pr(lt, 0.45, 1.25)))

    return base


def probe_media(mp4_path: Path) -> Dict[str, Any]:
    """用 ffprobe 讀取輸出成片規格做驗收。"""
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "stream=codec_type,codec_name,width,height,r_frame_rate,pix_fmt,sample_rate,bit_rate",
            "-show_entries", "format=duration,size",
            "-of", "json",
            str(mp4_path),
        ],
        text=True,
    )
    return json.loads(out)


def render_variant(
    cfg: Dict[str, Any],
    variant: Dict[str, Any],
    base_dir: Path,
    out_dir: Path,
    *,
    smoke_sec: Optional[float] = None,
    synthetic_mp4: Optional[Path] = None,
    synthetic_wav: Optional[Path] = None,
    card_cache: Optional[Dict[Tuple[Any, ...], Any]] = None,
) -> Path:
    vid = str(variant["id"])
    project = str(cfg.get("project", "s1_photo_trial"))
    scenes = variant["scenes"]
    full_dur = float(variant.get("duration", 16.0))
    dur = min(full_dur, smoke_sec) if smoke_sec is not None else full_dur
    total_frames = max(1, int(round(dur * FPS)))

    sub_max_w = int(variant.get("subtitle_max_w", cfg.get("subtitle_max_w", DEFAULT_SUBTITLE_MAX_W)))
    chrome_cfg = variant.get("chrome") or cfg.get("chrome") or {}
    chrome_left = str(chrome_cfg.get("left", ""))
    chrome_right = str(chrome_cfg.get("right", "@jimframe"))
    credit = str(variant.get("credit", cfg.get("credit", "")))
    sfx_gain = float(variant.get("sfx_gain", cfg.get("sfx_gain", 0.45)))

    # 準備每幕卡片（支援全域共用 media 或單幕覆寫；超過 dur 的幕次於 smoke 模式略過）
    base_media = cfg.get("media") or {}
    scene_cards: List[Any] = []
    for sc in scenes:
        if float(sc["start"]) >= dur or not sc.get("show_media", True):
            scene_cards.append(None)
            continue
        merged = dict(base_media)
        if isinstance(sc.get("media"), dict):
            merged.update(sc["media"])
        if "media_start" in sc:
            merged["start"] = sc["media_start"]
        if "media_duration" in sc:
            merged["duration"] = sc["media_duration"]
        if merged.get("path") or synthetic_mp4 is not None:
            scene_cards.append(load_card(merged, base_dir, synthetic_mp4=synthetic_mp4, cache=card_cache))
        else:
            scene_cards.append(None)

    starts = [float(sc["start"]) for sc in scenes]
    lights = [
        bool(sc.get("light", DEFAULT_SCENE_THEMES[i % len(DEFAULT_SCENE_THEMES)][2]))
        for i, sc in enumerate(scenes)
    ]

    def render_frame(t: float) -> bytes:
        t = min(t, max(0.001, dur - 0.001))
        idx = max(k for k in range(len(starts)) if starts[k] <= t)
        lt = t - starts[idx]
        base = render_scene_frame(scenes[idx], idx, lt, scene_cards[idx])
        if idx > 0 and lt < 0.4:
            prev_lt = max(0.0, starts[idx] - starts[idx - 1] - 0.001)
            prev = render_scene_frame(scenes[idx - 1], idx - 1, prev_lt, scene_cards[idx - 1])
            p = eio(lt / 0.4)
            r = int(lerp(0, 1400, p))
            mask = Image.new("L", (W, H), 0)
            ImageDraw.Draw(mask).ellipse((540 - r, 960 - r, 540 + r, 960 + r), fill=255)
            prev.paste(base, (0, 0), mask)
            base = prev

        draw_chrome(base, chrome_left, chrome_right, lights[idx])
        if credit:
            video_credit_line(base, credit, light=lights[idx])
        sc = scenes[idx]
        draw_subtitle(
            base,
            str(sc.get("zh") or ""),
            str(sc.get("en") or ""),
            list(sc.get("highlight") or []),
            lt,
            lights[idx],
            max_w=sub_max_w,
        )
        return base.convert("RGB").tobytes()

    out_dir.mkdir(parents=True, exist_ok=True)
    suffix = f"_smoke{smoke_sec:g}s" if smoke_sec is not None else ""
    out_mp4 = out_dir / f"{project}_{vid}{suffix}.mp4"

    voice_path = resolve_path(variant.get("voice"), base_dir)
    if (voice_path is None or not voice_path.exists()) and synthetic_wav is not None:
        voice_path = synthetic_wav
    elif variant.get("voice") and (voice_path is None or not voice_path.exists()):
        raise FileNotFoundError(f"找不到配音檔：{voice_path or variant.get('voice')}")

    with tempfile.TemporaryDirectory(prefix=f"s1_abc_{vid}_") as td:
        td_path = Path(td)
        sfx_wav = td_path / "sfx.wav"
        build_sfx_wav(scenes, dur, sfx_wav, seed=abs(hash(vid)) % 10000)

        cmd = [
            "ffmpeg", "-v", "error", "-y",
            "-f", "rawvideo",
            "-vcodec", "rawvideo",
            "-pix_fmt", "rgb24",
            "-s", f"{W}x{H}",
            "-r", str(FPS),
            "-i", "pipe:0",
        ]

        if voice_path is not None and voice_path.exists():
            cmd += ["-i", str(voice_path), "-i", str(sfx_wav)]
            af = (
                f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[v];"
                f"[2:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume={sfx_gain:.3f}[s];"
                f"[v][s]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,"
                f"{LOUDNORM_FILTER}[aout]"
            )
            cmd += ["-filter_complex", af, "-map", "0:v:0", "-map", "[aout]"]
        else:
            cmd += ["-i", str(sfx_wav)]
            af = f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume={sfx_gain:.3f},{LOUDNORM_FILTER}[aout]"
            cmd += ["-filter_complex", af, "-map", "0:v:0", "-map", "[aout]"]

        cmd += FFMPEG_VIDEO_ARGS + FFMPEG_AUDIO_ARGS + ["-t", f"{dur:.3f}", str(out_mp4)]

        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        assert proc.stdin is not None
        try:
            for n in range(total_frames):
                proc.stdin.write(render_frame(n / FPS))
        finally:
            proc.stdin.close()
        ret = proc.wait()
        if ret != 0:
            raise RuntimeError(f"ffmpeg 編碼失敗（exit={ret}）：{out_mp4}")

    return out_mp4


# ---------- 設定驗證與 Dry-Run ----------

def validate_config(cfg: Dict[str, Any], base_dir: Path, selected_ids: Optional[List[str]]) -> List[Dict[str, Any]]:
    errors: List[str] = []
    warnings: List[str] = []

    if not shutil.which("ffmpeg"):
        errors.append("找不到 ffmpeg，請先安裝 ffmpeg。")
    for fp in (SANS, BLK, SER, IT):
        if not os.path.isfile(fp):
            errors.append(f"找不到 S1 字體檔：{fp}")

    variants = cfg.get("variants")
    if not isinstance(variants, list) or not variants:
        errors.append("JSON 缺少 variants 陣列。")
        variants = []

    if selected_ids:
        want = {x.upper() for x in selected_ids}
        variants = [v for v in variants if str(v.get("id", "")).upper() in want]
        if not variants:
            errors.append(f"找不到指定的版本：{selected_ids}")

    sub_w = int(cfg.get("subtitle_max_w", DEFAULT_SUBTITLE_MAX_W))
    if sub_w > 900:
        warnings.append(f"subtitle_max_w={sub_w} 偏寬，建議維持 860px 以避開 IG 右側按鈕。")

    media = cfg.get("media") or {}
    mpath = resolve_path(media.get("path"), base_dir)
    if media.get("path") and (mpath is None or not mpath.exists()):
        warnings.append(f"共用素材目前不存在（正式渲染前請放入）：{mpath}")

    for v in variants:
        vid = v.get("id", "?")
        dur = float(v.get("duration", 0))
        if dur <= 0:
            errors.append(f"版本 {vid} 的 duration 必須 > 0。")
        elif dur > MAX_TRIAL_DURATION:
            warnings.append(f"版本 {vid} 時長 {dur}s 超過 20 秒建議上限。")

        scenes = v.get("scenes") or []
        if not scenes:
            errors.append(f"版本 {vid} 沒有任何 scenes。")
        else:
            if len(scenes) != 4:
                warnings.append(f"版本 {vid} 有 {len(scenes)} 幕（標準為 4 幕）。")
            prev_t = -1.0
            for i, sc in enumerate(scenes):
                st = float(sc.get("start", -1))
                if st < 0 or st <= prev_t:
                    errors.append(f"版本 {vid} 第 {i} 幕 start={st} 未嚴格遞增。")
                prev_t = st
                # 驗證色票是否合法
                parse_color(sc.get("bg"), OR)
                parse_color(sc.get("circle"), NV)

        vp = resolve_path(v.get("voice"), base_dir)
        if v.get("voice") and (vp is None or not vp.exists()):
            warnings.append(f"版本 {vid} 配音檔目前不存在：{vp}")

    for w_msg in warnings:
        print(f"[警告] {w_msg}")
    if errors:
        for e_msg in errors:
            print(f"[錯誤] {e_msg}", file=sys.stderr)
        sys.exit(1)

    return variants


def main() -> None:
    ap = argparse.ArgumentParser(description="個人攝影專用 S1 Trial Reels（A/B/C 三版）快速產片腳本")
    ap.add_argument("config", help="JSON 設定檔路徑（例：drafts/s1-photo-trial/sample_nyt_ps2027.json）")
    ap.add_argument("--variants", nargs="+", help="只產指定版本（例：--variants A B）")
    ap.add_argument("--output-dir", help="覆寫 JSON 的 output_dir")
    ap.add_argument("--dry-run", action="store_true", help="只檢查設定與素材路徑，不渲染")
    ap.add_argument("--smoke", type=float, default=None, help="煙霧測試秒數（例：--smoke 1.0）")
    ap.add_argument(
        "--synthetic-media",
        action="store_true",
        help="當設定檔的實拍或配音不存在時，自動以 ffmpeg 合成暫時測試素材（僅供煙霧測試）",
    )
    args = ap.parse_args()

    cfg_path = Path(args.config).resolve()
    base_dir = cfg_path.parent
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))

    variants = validate_config(cfg, base_dir, args.variants)
    out_dir = Path(args.output_dir).resolve() if args.output_dir else (base_dir / cfg.get("output_dir", "out")).resolve()

    print(f"專案：{cfg.get('project', 's1_photo_trial')}｜版本數：{len(variants)}｜字幕寬度：{cfg.get('subtitle_max_w', DEFAULT_SUBTITLE_MAX_W)}px")
    print(f"輸出資料夾：{out_dir}")
    print(f"視訊規格：{W}x{H} {FPS}fps {' '.join(FFMPEG_VIDEO_ARGS)}")
    print(f"音訊規格：{LOUDNORM_FILTER} {' '.join(FFMPEG_AUDIO_ARGS)}")

    if args.dry_run:
        for v in variants:
            print(f"  - [DRY-RUN OK] {v['id']}（{v.get('label', '')}）：{v.get('duration')}s，{len(v['scenes'])} 幕")
        return

    card_cache: Dict[Tuple[Any, ...], Any] = {}
    with tempfile.TemporaryDirectory(prefix="s1_synth_") as synth_td:
        synth_mp4 = synth_wav = None
        if args.synthetic_media:
            synth_mp4, synth_wav = create_synthetic_media(Path(synth_td), duration=max(12.0, args.smoke or 12.0))

        for v in variants:
            vid = v["id"]
            print(f"\n▶ 開始渲染版本 {vid}（{v.get('label', '')}）...")
            mp4 = render_variant(
                cfg,
                v,
                base_dir,
                out_dir,
                smoke_sec=args.smoke,
                synthetic_mp4=synth_mp4,
                synthetic_wav=synth_wav,
                card_cache=card_cache,
            )
            info = probe_media(mp4)
            vstream = next((s for s in info["streams"] if s["codec_type"] == "video"), {})
            astream = next((s for s in info["streams"] if s["codec_type"] == "audio"), {})
            size_kb = int(info["format"]["size"]) / 1024.0
            print(
                f"  ✅ 完成：{mp4.name}（{size_kb:.1f} KB｜"
                f"{vstream.get('width')}x{vstream.get('height')} {vstream.get('r_frame_rate')}fps "
                f"{vstream.get('codec_name')}/{vstream.get('pix_fmt')}｜"
                f"{astream.get('codec_name')} {astream.get('sample_rate')}Hz）"
            )


if __name__ == "__main__":
    main()
