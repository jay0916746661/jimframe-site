#!/usr/bin/env python3
"""reel-render：沒有 Claude 也能出片的 Reel 渲染器（2026-11-30 試作）。

在 GitHub Actions 上跑：讀一集的 episode.json（稿＋圖＋聲音設定），
產生 1080×1920、30fps 的 Reel：照片慢推（Ken Burns）、中英字幕、授權小字、
配音（＋選用配樂，側鏈壓低），最後做品質檢查。

用法：
  python3 render_reel.py episode.json --out out.mp4 [--workdir tmp] [--no-align]

episode.json 主要欄位（範例見 episodes/camerakong_a02_test.json）：
  brand, accent, bg            品牌名、品牌色、底色
  audio                        已有的配音檔（相對 episode.json）；沒有就看 tts
  tts: {engine, voice}         engine = elevenlabs（正式）或 edge（只限測試）
  music                        選用配樂檔，會自動壓在人聲底下
  images: {key: {src, crop, credit}}   src 可為 repo 路徑或網址；crop=[x,y,w,h]
  lines: [{zh, en, img}]       每一句口白＝一個畫面；字幕照原稿
"""
import argparse, json, math, os, subprocess, sys, shutil, time, urllib.request
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
PHOTO_Y, PHOTO_H = 420, 1080          # 中間 1080×1080 放照片（跟相機控一致）
REPO = Path(__file__).resolve().parents[2]

FONT_CANDIDATES = [
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc",
    "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc",
]


def font(size):
    for f in FONT_CANDIDATES:
        if os.path.exists(f):
            # index 2 = TC（繁中）在 Noto CJK ttc 裡；失敗就用 0
            for idx in (2, 0):
                try:
                    return ImageFont.truetype(f, size, index=idx)
                except Exception:
                    pass
    return ImageFont.load_default()


def sh(cmd):
    print("+", " ".join(map(str, cmd)), flush=True)
    subprocess.run(cmd, check=True)


def probe_duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", str(path)], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


# ---------- 素材 ----------
def fetch_image(spec, base, work):
    src = spec["src"]
    if src.startswith("http"):
        dst = work / ("img_" + str(abs(hash(src))) + ".jpg")
        if not dst.exists():
            for attempt in range(4):
                try:
                    req = urllib.request.Request(src, headers={"User-Agent": "jimframe-reel-render/1.0"})
                    dst.write_bytes(urllib.request.urlopen(req, timeout=60).read())
                    break
                except Exception as e:
                    print("下載失敗，重試", attempt, e, flush=True)
                    time.sleep(5 * (attempt + 1))
            else:
                raise SystemExit(f"圖片下載失敗：{src}")
        p = dst
    else:
        p = (base / src) if (base / src).exists() else (REPO / src)
    im = Image.open(p).convert("RGB")
    if spec.get("crop"):
        x, y, w, h = spec["crop"]
        im = im.crop((x, y, x + w, y + h))
    return im


def make_voice(ep, base, work):
    if ep.get("audio"):
        return (base / ep["audio"]).resolve()
    tts = ep.get("tts", {})
    text = "".join(l.get("say", l["zh"]) for l in ep["lines"])
    out = work / "voice.mp3"
    if tts.get("engine") == "elevenlabs":
        os.environ["TTS_TEXT"] = text
        if tts.get("voice"):
            os.environ["TTS_VOICE_ID"] = tts["voice"]
        os.environ.setdefault("TTS_MODEL_ID", "eleven_v4")
        sh([sys.executable, str(REPO / "tools/elevenlabs-tts/tts.py"), "--out", str(out)])
    elif tts.get("engine") == "edge":
        # 只給測試用：ElevenLabs 沒點數時驗證整條流程
        voices = [tts.get("voice", "zh-TW-HsiaoChenNeural"), "zh-TW-HsiaoChenNeural"]
        for i, vname in enumerate(voices * 2):
            try:
                sh(["edge-tts", "--voice", vname, "--text", text, "--write-media", str(out)]); break
            except subprocess.CalledProcessError:
                print("edge-tts 失敗，換一次", vname, flush=True); time.sleep(5)
        else:
            raise SystemExit("測試語音全部失敗")
    else:
        raise SystemExit("episode 沒有 audio 也沒有 tts 設定")
    return out


# ---------- 對時 ----------
def align(lines, voice, dur, no_align):
    """回傳每句的 (start, end)。用 faster-whisper 的字詞時間，依原稿字數比例對回去。"""
    weights = [max(1, len(l["zh"])) for l in lines]
    total = sum(weights)
    cum = [sum(weights[:i]) / total for i in range(len(lines) + 1)]
    if no_align:
        times = [c * dur for c in cum]
    else:
        from faster_whisper import WhisperModel
        model = WhisperModel(os.environ.get("WHISPER_MODEL", "base"), device="cpu", compute_type="int8")
        import numpy as np  # 自己用 ffmpeg 解碼，避開 PyAV 版本不合
        pcm = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(voice), "-ar", "16000", "-ac", "1",
                              "-f", "f32le", "-"], capture_output=True, check=True).stdout
        segs, _ = model.transcribe(np.frombuffer(pcm, dtype=np.float32), language="zh", word_timestamps=True, vad_filter=False)
        pts = []  # (累積字數, 時間)
        n = 0
        for s in segs:
            for w in (s.words or []):
                k = len(w.word.strip())
                if k == 0:
                    continue
                pts.append((n, w.start))
                n += k
                pts.append((n, w.end))
        if n < 4:
            times = [c * dur for c in cum]
        else:
            def t_at(frac):
                target = frac * n
                for (a, ta), (b, tb) in zip(pts, pts[1:]):
                    if a <= target <= b:
                        return ta if b == a else ta + (tb - ta) * (target - a) / (b - a)
                return pts[-1][1]
            times = [0.0] + [t_at(c) for c in cum[1:-1]] + [dur]
    spans = []
    for i in range(len(lines)):
        st = max(0.0, times[i] - (0.25 if i else 0))   # 開口前 0.25 秒切入
        spans.append([float(st), times[i + 1] - 0.25 if i + 1 < len(lines) else dur])
    for i in range(len(spans) - 1):
        spans[i][1] = spans[i + 1][0]
    return spans


# ---------- 畫面 ----------
def wrap(draw, text, f, maxw):
    out, cur = [], ""
    tokens = text.split(" ") if text.isascii() else list(text)
    sep = " " if text.isascii() else ""
    for tok in tokens:
        ch = (sep + tok) if (cur and sep) else tok
        if draw.textlength(cur + ch, font=f) > maxw and cur:
            out.append(cur)
            cur = ch.lstrip()
        else:
            cur += ch
    if cur:
        out.append(cur)
    return out


def static_layer(ep, line, credit):
    """不會動的那一層（品牌列、字幕、授權），每句先畫好一次。"""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    accent = ep.get("accent", "#E8A33C")
    d.text((60, 300), ep.get("brand", ""), font=font(46), fill=accent)
    if ep.get("title"):
        d.text((60, 220), ep["title"], font=font(40), fill=(255, 255, 255, 200))
    if credit:
        d.text((60, PHOTO_Y + PHOTO_H + 14), credit, font=font(26), fill=(200, 200, 200, 230))
    y = PHOTO_Y + PHOTO_H + 80
    fz = font(54)
    for t in wrap(d, line["zh"], fz, W - 120)[:2]:
        d.text((60, y), t, font=fz, fill="white", stroke_width=2, stroke_fill="black")
        y += 74
    if line.get("en"):
        fe = font(32)
        for t in wrap(d, line["en"], fe, W - 120)[:2]:
            d.text((60, y + 6), t, font=fe, fill=(220, 220, 220))
            y += 44
    return layer


def cover_fit(im, w, h):
    s = max(w / im.width, h / im.height)
    return im.resize((math.ceil(im.width * s), math.ceil(im.height * s)), Image.LANCZOS)


def render(ep, base, work, out, no_align):
    work.mkdir(parents=True, exist_ok=True)
    out.parent.mkdir(parents=True, exist_ok=True)
    voice = make_voice(ep, base, work)
    dur = probe_duration(voice) + 0.6
    spans = align(ep["lines"], voice, dur, no_align)
    print("對時：", [(round(a, 2), round(b, 2)) for a, b in spans], flush=True)

    imgs = {k: fetch_image(v, base, work) for k, v in ep["images"].items()}
    bg_color = ep.get("bg", "#1d1d1f")
    bg = Image.new("RGB", (W, H), bg_color)

    scenes = []
    for i, line in enumerate(ep["lines"]):
        im = imgs[line["img"]]
        # 先放大到比框大 12%，讓慢推有空間
        big = cover_fit(im, int(W * 1.12), int(PHOTO_H * 1.12))
        blur = cover_fit(im, W, H)
        bx, by = (blur.width - W) // 2, (blur.height - H) // 2
        blur = blur.crop((bx, by, bx + W, by + H)).filter(ImageFilter.GaussianBlur(40))
        blur = Image.blend(blur, bg, 0.72)
        credit = ep["images"][line["img"]].get("credit", "")
        scenes.append((big, blur, static_layer(ep, line, credit)))

    raw = work / "video.mp4"
    total_frames = int(dur * FPS)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
                           "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", str(raw)],
                          stdin=subprocess.PIPE)
    si = 0
    for fi in range(total_frames):
        t = fi / FPS
        while si + 1 < len(spans) and t >= spans[si + 1][0]:
            si += 1
        big, blur, layer = scenes[si]
        a, b = spans[si]
        p = min(1, max(0, (t - a) / max(0.1, b - a)))
        p = p * p * (3 - 2 * p)
        z = 1.0 + 0.10 * p if si % 2 == 0 else 1.10 - 0.10 * p   # 推近／拉遠交替
        cw, ch = int(big.width / z / 1.12 * 1.0), int(big.height / z / 1.12)
        cw, ch = min(cw, big.width), min(ch, big.height)
        dx = (big.width - cw) * (0.5 + (0.25 if si % 3 == 1 else -0.25 if si % 3 == 2 else 0) * (p - 0.5))
        dy = (big.height - ch) / 2
        crop = big.crop((int(dx), int(dy), int(dx) + cw, int(dy) + ch)).resize((W, PHOTO_H), Image.BILINEAR)
        frame = blur.copy()
        frame.paste(crop, (0, PHOTO_Y))
        # 換場前後 0.2 秒淡入
        if fi and t - a < 0.2 and si > 0:
            prev = scenes[si - 1]
            alpha = (t - a) / 0.2
            frame = Image.blend(prev[1], frame, max(0.0, min(1.0, alpha)))
        frame.paste(layer, (0, 0), layer)
        ff.stdin.write(frame.tobytes())
    ff.stdin.close()
    if ff.wait() != 0:
        raise SystemExit("ffmpeg 影像編碼失敗")

    # 聲音：人聲（＋配樂側鏈壓低）→ -14 LUFS
    if ep.get("music"):
        music = (base / ep["music"]).resolve()
        af = ("[2:a]volume=-7dB,aloop=loop=-1:size=2e9[m];[1:a]asplit=2[v][sc];"
              "[m][sc]sidechaincompress=threshold=0.05:ratio=6:attack=20:release=400[md];"
              "[v][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.2:LRA=11[a]")
        ins = ["-i", str(voice), "-i", str(music)]
    else:
        af = "[1:a]apad=pad_dur=0.6,loudnorm=I=-14:TP=-1.2:LRA=11[a]"
        ins = ["-i", str(voice)]
    sh(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), *ins, "-filter_complex", af,
        "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
        "-maxrate", "5M", "-bufsize", "10M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
        "-shortest", "-movflags", "+faststart", str(out)])
    check(out)


def check(out):
    """自動驗收：長度、大小、不是黑畫面。失敗就讓 workflow 變紅，watchdog 會通知。"""
    d = probe_duration(out)
    size = out.stat().st_size / 1e6
    fr = out.with_suffix(".check.png")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(d / 2), "-i", str(out),
                    "-frames:v", "1", str(fr)], check=True)
    lum = sum(Image.open(fr).convert("L").getdata()) / (W * H)
    print(f"驗收：長度 {d:.1f}s、大小 {size:.1f}MB、中段亮度 {lum:.0f}", flush=True)
    problems = []
    if not 8 <= d <= 90:
        problems.append("長度不在 8–90 秒")
    if size > 25:
        problems.append("超過 25MB")
    if lum < 8:
        problems.append("中段畫面全黑")
    if problems:
        raise SystemExit("驗收失敗：" + "、".join(problems))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("--out", required=True)
    ap.add_argument("--workdir", default="/tmp/reel-render")
    ap.add_argument("--no-align", action="store_true")
    a = ap.parse_args()
    ep_path = Path(a.episode).resolve()
    ep = json.loads(ep_path.read_text(encoding="utf-8"))
    render(ep, ep_path.parent, Path(a.workdir), Path(a.out).resolve(), a.no_align)
