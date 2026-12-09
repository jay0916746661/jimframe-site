#!/usr/bin/env python3
"""科技圖卡 Reel（AI科技101 蘋果產品線質感）——GitHub Actions 出片 v2。

  python3 render_tech.py episode.json --outdir out [--no-align] [--preview 2,8,15]

流程：配音 → 對時 → engine.html 逐格截圖 → 程式合成配樂＋音效＋ducking
     → 三版（配音配樂版／人聲音效版／只有人聲版）→ -14 LUFS → 自動驗收。
episode 格式見 ../STYLE_GUIDE.md 第 4 節與 ../episodes/camerakong_a02_tech.json。
"""
import argparse, json, os, shutil, subprocess, sys, asyncio
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import render_reel as base          # 沿用 v1 的配音、抓圖、對時、驗收
import audio as au

LEAD, TAIL, FPS = 0.35, 1.1, 30
HERE = Path(__file__).resolve().parent
VEO_EXT = (".mp4", ".mov", ".m4v", ".webm")
MIN_SPEED = 0.6          # 影片比該句短時最慢放到 0.6 倍，再不夠就定格最後一格


def veo_dir():
    """Veo 影片資料夾：環境變數 VEO_DIR，沒設就找 Mac 的 Google Drive 同步路徑。"""
    if os.environ.get("VEO_DIR"):
        return Path(os.environ["VEO_DIR"]).expanduser()
    for d in sorted(Path.home().glob("Library/CloudStorage/GoogleDrive-*/*/AI 共同大腦/20_Gemini交件/veo影片")):
        return d
    return Path.home() / "Library/CloudStorage/GoogleDrive/AI 共同大腦/20_Gemini交件/veo影片"


def find_veo(code):
    """依檔名或代號（V001、L-003…）找影片；找不到回傳 None。"""
    d = veo_dir()
    if not d.is_dir():
        return None
    p = d / code
    if p.is_file():
        return p
    key = code.lower()
    vids = sorted(f for f in d.iterdir() if f.suffix.lower() in VEO_EXT)
    for f in vids:                       # 代號完全等於檔名（不含副檔名）
        if f.stem.lower() == key:
            return f
    for f in vids:                       # 檔名以代號開頭，例如 V001_咖啡.mp4
        if f.stem.lower().startswith(key):
            return f
    return None


def veo_frames(src, length, work, idx):
    """把影片裁成 9:16、對成該句長度，抽成 30fps 的 JPG，回傳 {pattern, count, fps}。"""
    out = work / f"veo{idx}"
    shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)
    need = length + 0.5                  # 前後淡入淡出多留一點
    cd = base.probe_duration(src)
    speed = 1.0 if cd >= need else max(MIN_SPEED, cd / need)   # <1 ＝放慢
    # 裁掉右下角浮水印區（右 6%、下 10%），再置中裁成 9:16 滿版
    vf = (f"crop=iw*0.94:ih*0.90:0:0,scale=-2:{base.H}:flags=lanczos,crop={base.W}:{base.H},"
          f"setpts=PTS/{speed:.4f},fps={FPS},tpad=stop_mode=clone:stop_duration={need:.2f}")
    base.sh(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-an", "-vf", vf, "-t", f"{need:.2f}",
             "-q:v", "3", str(out / "f_%04d.jpg")])
    count = len(list(out.glob("f_*.jpg")))
    print(f"Veo 第 {idx + 1} 句：{src.name}，片長 {cd:.1f}s → 句長 {length:.1f}s，速度 {speed:.2f}x", flush=True)
    return {"pattern": out.as_uri() + "/f_%04d.jpg", "count": count, "fps": FPS}


def resolve_veo(v, length, work, idx):
    """["veo", 代號, 說明, (英文)] → 有檔就回 veo 場景；沒檔或失敗就退回 word 卡（只警告、不中斷）。"""
    code, note = v[1], (v[2] if len(v) > 2 else "")
    try:
        src = find_veo(code)
        if src:
            return ["veo", code, note, veo_frames(src, length, work, idx)]
        print(f"⚠️ 找不到 Veo 影片「{code}」（VEO_DIR={veo_dir()}），第 {idx + 1} 句退回 word 卡", flush=True)
    except Exception as e:                # 壞檔、ffmpeg 失敗也照樣出片
        print(f"⚠️ Veo「{code}」處理失敗（{e}），第 {idx + 1} 句退回 word 卡", flush=True)
    return ["word", note or code] + ([v[3]] if len(v) > 3 else [])


def prep(ep, ep_dir, work, no_align):
    voice = base.make_voice(ep, ep_dir, work)
    vd = base.probe_duration(voice)
    spans = base.align(ep["lines"], voice, vd, no_align)
    dur = vd + LEAD + TAIL
    imgdir = work / "img"; imgdir.mkdir(parents=True, exist_ok=True)
    files = {}
    for k, spec in ep.get("images", {}).items():
        im = base.fetch_image(spec, ep_dir, work)
        im.thumbnail((2000, 2000)); p = imgdir / f"{k}.jpg"; im.save(p, quality=92); files[k] = p
    scenes, caps = [], []
    for i, (line, (a, b)) in enumerate(zip(ep["lines"], spans)):
        st = a + LEAD - (0.18 if i else LEAD)
        en = (spans[i + 1][0] + LEAD - 0.18) if i + 1 < len(spans) else dur - 0.4
        v = list(line["v"])
        if v[0] == "veo":
            v = resolve_veo(v, en - st, work, i)
        if v[0] == "photo":
            key = v[1]
            credit = ep["images"][key].get("credit", "")
            v = ["photo", files[key].as_uri(), v[2] if len(v) > 2 else "", credit, v[3] if len(v) > 3 else "wide"]
        scenes.append({"start": round(st, 3), "end": round(en, 3), "v": v})
        caps.append({"start": round(a + LEAD, 3), "end": round(en + 0.18, 3), "zh": line["zh"],
                     "en": line.get("en", ""), "hl": line.get("hl", [])})
    data = {"tag": ep.get("tag", ""), "brand": ep.get("brand", ""), "accent": ep.get("accent", ["#9fd3ff", "#c9a6ff"]),
            "duration": round(dur, 3), "scenes": scenes, "caps": caps}
    return voice, dur, data


async def frames(data, dur, out_mp4, preview=None, prevdir=None):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--allow-file-access-from-files", "--disable-web-security"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.goto((HERE / "engine.html").as_uri())
        await pg.evaluate("d=>build(d)", data)
        await pg.evaluate("Promise.all([...document.images].map(i=>i.decode().catch(()=>0)))")
        has_veo = any(s["v"][0] == "veo" for s in data["scenes"])
        VDEC = "Promise.all([...document.querySelectorAll('.vv img')].map(i=>i.src?i.decode().catch(()=>0):0))"
        await pg.evaluate("document.fonts.ready")
        if preview:
            prevdir.mkdir(parents=True, exist_ok=True)
            for t in preview:
                await pg.evaluate(f"render({t})")
                if has_veo: await pg.evaluate(VDEC)
                await pg.screenshot(path=str(prevdir / f"prev_{t:05.1f}.jpg"), type="jpeg", quality=85)
            await b.close(); return
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS),
                               "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
                               "-pix_fmt", "yuv420p", str(out_mp4)], stdin=subprocess.PIPE)
        n = int(dur * FPS)
        for i in range(n):
            await pg.evaluate(f"render({i / FPS:.4f})")
            if has_veo: await pg.evaluate(VDEC)
            ff.stdin.write(await pg.screenshot(type="jpeg", quality=92))
            if i % 150 == 0: print(f"畫面 {i}/{n}", flush=True)
        ff.stdin.close(); ff.wait(); await b.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode"); ap.add_argument("--outdir", required=True)
    ap.add_argument("--workdir", default="/tmp/reel-tech"); ap.add_argument("--no-align", action="store_true")
    ap.add_argument("--preview", help="只出這幾秒的靜態預覽，例如 2,8,15")
    a = ap.parse_args()
    ep_path = Path(a.episode).resolve(); ep = json.loads(ep_path.read_text(encoding="utf-8"))
    work = Path(a.workdir); work.mkdir(parents=True, exist_ok=True)
    out = Path(a.outdir).resolve(); out.mkdir(parents=True, exist_ok=True)
    voice, dur, data = prep(ep, ep_path.parent, work, a.no_align)
    (work / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    if a.preview:
        asyncio.run(frames(data, dur, None, [float(x) for x in a.preview.split(",")], out)); return
    vid = work / "video.mp4"
    asyncio.run(frames(data, dur, vid))
    mixes = au.mix(voice, LEAD, data["scenes"], dur, work, ep.get("look", {}))
    name = ep.get("id", ep_path.stem)
    for k, label in [("A", "配音配樂版"), ("B", "人聲音效版"), ("C", "只有人聲版")]:
        o = out / f"{name}_{label}.mp4"
        base.sh(["ffmpeg", "-y", "-loglevel", "error", "-i", str(vid), "-i", str(mixes[k]),
                 "-af", "loudnorm=I=-14:TP=-1.2:LRA=11", "-ar", "48000", "-map", "0:v", "-map", "1:a",
                 "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "3M", "-bufsize", "6M",
                 "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(o)])
        base.check(o)


if __name__ == "__main__":
    main()
