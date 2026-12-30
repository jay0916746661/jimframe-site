"""共用設定、文稿、字體與影片輸出工具（T041 jimframe 快門速度三種風格試驗）。"""
import os
import subprocess
import wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
DUR = 19.0
N_FRAMES = int(round(DUR * FPS))
SR = 48000

# T041 共用文稿（嚴格照更新後任務卡五點，只用卡片寫的數字並保留「約」「通常」「經驗法則」）
# 6 段時間軸，共 19.0 秒；縮圖取 1, 5, 10, 15 秒分別落在第 0, 1, 3, 4 段
BEATS = [
    {
        "t0": 0.0,
        "t1": 2.4,
        "zh": "快門快一點、慢一點，照片差在哪？",
        "hl": ["快一點", "慢一點"],
        "en_script": "Shutter Speed",
        "en_sub": "FAST VS SLOW",
        "ransom": "SHUTTER?",
        "cam_lcd": '1/1000  ·  1/60  ·  2"',
        "cam_note": "SHUTTER",
    },
    {
        "t0": 2.4,
        "t1": 5.6,
        "zh": '快門就是相機「睜眼」的時間，常見寫法 1/1000、1/60、2"（2 秒）。',
        "hl": ["「睜眼」", "1/1000", "1/60", '2"'],
        "en_script": "Open & Close",
        "en_sub": "HOW LONG LIGHT ENTERS",
        "ransom": "OPEN EYE",
        "cam_lcd": '1/1000  |  1/60  |  2"',
        "cam_note": '2" = 2 秒',
    },
    {
        "t0": 5.6,
        "t1": 9.0,
        "zh": "快門快（約 1/1000 秒以上）：動作被凍結，噴起來的水花、跑步的人都停在半空。",
        "hl": ["快門快", "約 1/1000 秒以上", "凍結"],
        "en_script": "Freeze Motion",
        "en_sub": "SPLASH & RUNNER MID-AIR",
        "ransom": "FREEZE!",
        "cam_lcd": "1/1000+",
        "cam_note": "約 1/1000 秒以上",
    },
    {
        "t0": 9.0,
        "t1": 12.6,
        "zh": "快門慢（約 1/4～幾秒，要用腳架）：動的東西拉出軌跡，流水變成絲；車燈光軌通常要好幾秒。",
        "hl": ["快門慢", "約 1/4～幾秒", "通常要好幾秒"],
        "en_script": "Light & Silk",
        "en_sub": "TRAILS OF MOTION",
        "ransom": "MOTION",
        "cam_lcd": '1/4" ~ s',
        "cam_note": "約 1/4～幾秒（腳架）｜車軌通常好幾秒",
    },
    {
        "t0": 12.6,
        "t1": 16.0,
        "zh": "手拿著拍的經驗法則：快門至少要「1／焦距」，例如 50mm 鏡頭用 1/50 秒以上，再慢就容易手震糊掉。",
        "hl": ["經驗法則", "1／焦距", "50mm", "1/50 秒以上", "手震糊掉"],
        "en_script": "Camera Shake",
        "en_sub": "HANDHELD RULE OF THUMB",
        "ransom": "BLUR!!",
        "cam_lcd": "50mm -> 1/50s+",
        "cam_note": "經驗法則：至少 1／焦距",
    },
    {
        "t0": 16.0,
        "t1": 19.0,
        "zh": "想凍結就調快，想拉出動感就調慢。",
        "zh2": "每週一個攝影小技巧 @jimframe",
        "hl": ["調快", "調慢"],
        "en_script": "Fast or Slow",
        "en_sub": "WEEKLY PHOTO TIP",
        "ransom": "@JIMFRAME",
        "cam_lcd": '1/1000s+  VS  1/4"~s',
        "cam_note": "約 1/1000 秒以上 ｜ 約 1/4～幾秒",
    },
]

# ---------- 字體解析（macOS 優先，附 Linux fallback） ----------
def _pick_font(candidates):
    for path, idx in candidates:
        if os.path.exists(path):
            return (path, idx)
    raise FileNotFoundError(f"找不到可用字體：{candidates}")

FONT_ZH_SANS = _pick_font([
    ("/System/Library/Fonts/STHeiti Medium.ttc", 0),
    ("/System/Library/Fonts/Hiragino Sans GB.ttc", 0),
    ("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 3),
])
FONT_ZH_SERIF = _pick_font([
    ("/System/Library/Fonts/Supplemental/Songti.ttc", 2),  # Songti TC Bold
    ("/System/Library/Fonts/Supplemental/Songti.ttc", 0),
    ("/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc", 3),
])
FONT_SCRIPT = _pick_font([
    ("/System/Library/Fonts/Supplemental/SnellRoundhand.ttc", 0),
    ("/System/Library/Fonts/Supplemental/Brush Script.ttf", 0),
    ("/System/Library/Fonts/Supplemental/Georgia Italic.ttf", 0),
])
FONT_SERIF_ITALIC = _pick_font([
    ("/System/Library/Fonts/Supplemental/Georgia Italic.ttf", 0),
    ("/System/Library/Fonts/Supplemental/Baskerville.ttc", 0),
    ("/System/Library/Fonts/Supplemental/Didot.ttc", 0),
])
FONT_DISPLAY_BOLD = _pick_font([
    ("/System/Library/Fonts/HelveticaNeue.ttc", 9),  # Condensed Black
    ("/System/Library/Fonts/Supplemental/Impact.ttf", 0),
    ("/System/Library/Fonts/HelveticaNeue.ttc", 1),
])
FONT_IMPACT = _pick_font([
    ("/System/Library/Fonts/Supplemental/Impact.ttf", 0),
    ("/System/Library/Fonts/HelveticaNeue.ttc", 9),
])
FONT_TYPEWRITER = _pick_font([
    ("/System/Library/Fonts/Supplemental/AmericanTypewriter.ttc", 0),
    ("/System/Library/Fonts/Supplemental/Courier New Bold.ttf", 0),
    ("/System/Library/Fonts/Courier.ttc", 0),
])
FONT_COURIER = _pick_font([
    ("/System/Library/Fonts/Supplemental/Courier New Bold.ttf", 0),
    ("/System/Library/Fonts/Courier.ttc", 0),
])
FONT_FUTURA = _pick_font([
    ("/System/Library/Fonts/Supplemental/Futura.ttc", 0),
    ("/System/Library/Fonts/HelveticaNeue.ttc", 1),
])
FONT_MARKER = _pick_font([
    ("/System/Library/Fonts/MarkerFelt.ttc", 0),
    ("/System/Library/Fonts/Supplemental/Chalkduster.ttf", 0),
    ("/System/Library/Fonts/HelveticaNeue.ttc", 1),
])

_FONT_CACHE = {}

def get_font(spec, size):
    path, idx = spec
    key = (path, idx, int(size))
    if key not in _FONT_CACHE:
        try:
            _FONT_CACHE[key] = ImageFont.truetype(path, int(size), index=idx)
        except Exception:
            _FONT_CACHE[key] = ImageFont.truetype(path, int(size))
    return _FONT_CACHE[key]


# ---------- 緩動與工具 ----------
def cl(x, a=0.0, b=1.0):
    return max(a, min(b, x))

def prog(t, a, b):
    if b <= a:
        return 1.0 if t >= a else 0.0
    return cl((t - a) / (b - a))

def eo(x):
    x = cl(x)
    return 1.0 - (1.0 - x) ** 3

def eio(x):
    x = cl(x)
    return 4 * x ** 3 if x < 0.5 else 1.0 - (-2 * x + 2) ** 3 / 2

def back(x, s=1.65):
    x = cl(x) - 1.0
    return x * x * ((s + 1.0) * x + s) + 1.0

def lerp(a, b, x):
    return a + (b - a) * x

def wrap_zh(txt, fnt, maxw, draw):
    out, cur = [], ""
    for ch in txt:
        if draw.textlength(cur + ch, font=fnt) > maxw and cur:
            out.append(cur)
            cur = ch
        else:
            cur += ch
    if cur:
        out.append(cur)
    for i in range(1, len(out)):
        if out[i] and out[i][0] in "，。、？！）》：；":
            out[i - 1] += out[i][0]
            out[i] = out[i][1:]
    return [o for o in out if o]

def beat_index(t):
    for i, b in enumerate(BEATS):
        if b["t0"] <= t < b["t1"]:
            return i
    return len(BEATS) - 1


# ---------- 音效合成基礎 ----------
def lp1(x, a):
    y = np.zeros_like(x)
    v = 0.0
    for k in range(len(x)):
        v += a * (x[k] - v)
        y[k] = v
    return y

def env_ad(n, att, dec):
    t = np.arange(n) / SR
    return np.minimum(1.0, t / max(1e-5, att)) * np.exp(-np.maximum(0.0, t - att) / max(1e-5, dec))

def write_wav(path, mono):
    mono = np.tanh(mono * 1.15) * 0.9
    st = np.stack([mono, mono], axis=1)
    pcm = (np.clip(st, -1.0, 1.0) * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


# ---------- 影片與縮圖輸出 ----------
def encode_video(frame_iter, audio_wav, out_mp4):
    os.makedirs(os.path.dirname(os.path.abspath(out_mp4)), exist_ok=True)
    cmd = [
        "ffmpeg", "-y", "-v", "warning",
        "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", str(FPS),
        "-i", "pipe:0",
        "-i", audio_wav,
        "-c:v", "libx264", "-preset", "medium", "-crf", "20",
        "-maxrate", "5M", "-bufsize", "10M",
        "-pix_fmt", "yuv420p",
        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
        "-c:a", "aac", "-b:a", "192k", "-ar", str(SR),
        "-shortest", "-movflags", "+faststart",
        out_mp4,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    try:
        for img in frame_iter:
            if img.mode != "RGB":
                img = img.convert("RGB")
            proc.stdin.write(img.tobytes())
    finally:
        proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError(f"ffmpeg 編碼失敗 (code={rc}): {out_mp4}")

def extract_thumbnails(mp4_path, out_dir, prefix, times=(1, 5, 10, 15)):
    os.makedirs(out_dir, exist_ok=True)
    paths = []
    for sec in times:
        out_jpg = os.path.join(out_dir, f"{prefix}_{sec:02d}s.jpg")
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error",
                "-ss", str(sec), "-i", mp4_path,
                "-frames:v", "1", "-q:v", "2",
                out_jpg,
            ],
            check=True,
        )
        paths.append(out_jpg)
    return paths
