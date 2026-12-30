"""S1 第二版（jimframe-shutter-s1-v2）：對齊藝術101 mh64 品質標準。

特點：
- 主畫面使用 Google Drive「AI 共同大腦/20_Gemini交件/veo影片」的 4 支 Veo 實拍感片段
  （檔名含 splash / trails / waterfall / shutter）；缺任何一支即中止等待，絕不以手繪圖示替代。
- 自動裁切 Veo 右下浮水印、左上標註「AI 動畫示意（Gemini Veo）」。
- 冷色高級配色：墨黑 #121214、靛藍 #1B2556、冷灰白 #EDEDEA、單一強調色金 #C9A24A（禁止米黃／黃色紙板）。
- 大號襯線數字秀快門參數（1/1000、1/4″、1/50），英文書寫體小標（Freeze / Trails / Hand-held），雙語字幕。
- 每 1–1.5 秒一個動作（卡片掉入、金線圈重點、數字滾動、蓋章震動、掃光、雙卡擺動＋VS），30fps 滑順輸出。

用法：
  python3 tools/video-styles/jimframe/render_s1_v2.py --check
  python3 tools/video-styles/jimframe/render_s1_v2.py
"""
import argparse
import glob
import math
import os
import random
import shutil
import subprocess
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from common import (
    W, H, FPS, DUR, N_FRAMES, SR,
    FONT_ZH_SANS, FONT_ZH_SERIF, FONT_SCRIPT, FONT_SERIF_ITALIC,
    get_font, cl, prog, eo, eio, back, lerp, wrap_zh,
    lp1, env_ad, write_wav, encode_video, extract_thumbnails,
)

# ---------- 冷色高級色票（禁止米黃、黃色紙板） ----------
INK = (18, 18, 20)            # #121214 墨黑
INDIGO = (27, 37, 86)         # #1B2556 靛藍
COOL_WHITE = (237, 237, 234)  # #EDEDEA 冷灰白
CARD_PAPER = (242, 243, 245)  # 冷白紙卡邊
GOLD = (201, 162, 74)         # #C9A24A 單一強調色（金）
WHITE = (255, 255, 255)
SLATE = (72, 78, 92)

DEFAULT_VEO_DIR = os.path.expanduser(
    "~/Library/CloudStorage/GoogleDrive-jay0916746661@gmail.com/"
    "我的雲端硬碟/AI 共同大腦/20_Gemini交件/veo影片"
)
DEFAULT_OUT_DIR = os.path.expanduser(
    "~/Library/CloudStorage/GoogleDrive-jay0916746661@gmail.com/"
    "我的雲端硬碟/AI 共同大腦/20_Gemini交件/antigravity/T041"
)
TMP_VEO_CACHE = "/tmp/t041_s1_v2_veo"
TMP_OUT_DIR = "/tmp/t041_build"

REQUIRED_CLIPS = ("shutter", "splash", "waterfall", "trails")

# T041 第二版共用文稿（嚴格照任務卡五點，只用指定數字並保留「約」「通常」「經驗法則」）
V2_BEATS = [
    {
        "t0": 0.0,
        "t1": 2.4,
        "zh": "快門快一點、慢一點，照片差在哪？",
        "en": "Faster or slower shutter — what changes?",
        "hl": ["快一點", "慢一點"],
        "light": False,
    },
    {
        "t0": 2.4,
        "t1": 5.6,
        "zh": '快門就是相機「睜眼」的時間，常見寫法 1/1000、1/60、2"（2 秒）。',
        "en": 'How long the camera opens its eye: 1/1000, 1/60, 2" (2s).',
        "hl": ["「睜眼」", "1/1000", "1/60", '2"'],
        "light": True,
    },
    {
        "t0": 5.6,
        "t1": 9.0,
        "zh": "快門快（約 1/1000 秒以上）：動作被凍結，噴起來的水花、跑步的人都停在半空。",
        "en": "Fast shutter (~1/1000s+): splash & motion frozen mid-air.",
        "hl": ["快門快", "約 1/1000 秒以上", "凍結"],
        "light": False,
    },
    {
        "t0": 9.0,
        "t1": 12.6,
        "zh": "快門慢（約 1/4～幾秒，要用腳架）：動的東西拉出軌跡，流水變成絲；車燈光軌通常要好幾秒。",
        "en": "Slow shutter (~1/4s to seconds, tripod): silky water & light trails.",
        "hl": ["快門慢", "約 1/4～幾秒", "通常要好幾秒"],
        "light": False,
    },
    {
        "t0": 12.6,
        "t1": 16.0,
        "zh": "手拿著拍的經驗法則：快門至少要「1／焦距」，例如 50mm 鏡頭用 1/50 秒以上，再慢就容易手震糊掉。",
        "en": "Handheld rule of thumb: at least 1/focal length (50mm -> 1/50s+).",
        "hl": ["經驗法則", "1／焦距", "50mm", "1/50 秒以上", "手震糊掉"],
        "light": False,
    },
    {
        "t0": 16.0,
        "t1": 19.0,
        "zh": "想凍結就調快，想拉出動感就調慢。",
        "zh2": "每週一個攝影小技巧 @jimframe",
        "en": "Faster to freeze, slower for motion.",
        "hl": ["調快", "調慢"],
        "light": True,
    },
]


# ---------- Veo 素材搜尋與裁切（裁掉右下浮水印） ----------
def find_veo_clips(veo_dir):
    found = {}
    if not os.path.isdir(veo_dir):
        return found
    files = sorted(os.listdir(veo_dir))
    for key in REQUIRED_CLIPS:
        for fn in files:
            low = fn.lower()
            if key in low and low.endswith((".mp4", ".mov", ".m4v")):
                found[key] = os.path.join(veo_dir, fn)
                break
    return found


def extract_veo_frames(clip_path, out_dir, max_sec=4.5):
    """抽 30fps 影格並裁掉右下角 10%（去除 Gemini Veo 浮水印）。"""
    os.makedirs(out_dir, exist_ok=True)
    # 先清舊影格
    for old in glob.glob(os.path.join(out_dir, "*.jpg")):
        os.remove(old)
    vf = (
        "crop=iw*0.88:ih*0.88:0:0,"
        "scale=1080:1920:force_original_aspect_ratio=increase,"
        "crop=1080:1920,fps=30"
    )
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error",
            "-i", clip_path, "-t", str(max_sec),
            "-vf", vf, "-q:v", "2",
            os.path.join(out_dir, "%04d.jpg"),
        ],
        check=True,
    )
    frames = sorted(glob.glob(os.path.join(out_dir, "*.jpg")))
    if not frames:
        raise RuntimeError(f"Veo 影格抽取失敗：{clip_path}")
    return frames


class VeoBank:
    def __init__(self, clip_map):
        self.frames = {}
        self._img_cache = {}
        for key, path in clip_map.items():
            sub = os.path.join(TMP_VEO_CACHE, key)
            print(f"[S1-v2] 抽取 Veo 影格（裁浮水印）：{key} <- {os.path.basename(path)}")
            self.frames[key] = extract_veo_frames(path, sub)

    def get_full(self, key, lt):
        paths = self.frames[key]
        idx = int(lt * FPS) % len(paths)
        p = paths[idx]
        if p not in self._img_cache:
            self._img_cache[p] = Image.open(p).convert("RGBA")
        return self._img_cache[p]

    def get_card(self, key, lt, card_h=680, aspect=0.78, margin=16):
        """從 Veo 9:16 影格中央取景並包成冷白紙卡＋柔陰影。"""
        src = self.get_full(key, lt)
        # 取中央區域做紙卡
        cw = int(card_h * aspect)
        crop_w = min(src.width, int(src.height * aspect))
        crop_h = int(crop_w / aspect)
        x0 = (src.width - crop_w) // 2
        y0 = (src.height - crop_h) // 2
        cropped = src.crop((x0, y0, x0 + crop_w, y0 + crop_h)).resize((cw, card_h), Image.LANCZOS)

        c = Image.new("RGBA", (cw + 2 * margin, card_h + 2 * margin), CARD_PAPER + (255,))
        c.paste(cropped, (margin, margin))
        sh = Image.new("RGBA", (c.width + 72, c.height + 72), (0, 0, 0, 0))
        m = Image.new("L", (c.width, c.height), 150)
        sh.paste((0, 0, 0, 255), (36, 48), m)
        sh = sh.filter(ImageFilter.GaussianBlur(20))
        sh.alpha_composite(c, (36, 36))
        return sh


# ---------- 共用繪圖工具（對齊 motion_mh64_example.py） ----------
def place(base, layer, cx, cy, scale=1.0, rot=0.0, alpha=1.0):
    if scale <= 0.01 or alpha <= 0.01:
        return
    im = layer
    if abs(scale - 1.0) > 1e-3:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BILINEAR)
    if abs(rot) > 0.05:
        im = im.rotate(rot, Image.BILINEAR, expand=True)
    if alpha < 0.999:
        a = im.getchannel("A").point(lambda v: int(v * alpha))
        im = im.copy()
        im.putalpha(a)
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


_TL = {}

def tl(txt, font_spec, size, fill, stroke=0, sfill=(0, 0, 0)):
    k = (txt, font_spec, size, fill, stroke, sfill)
    if k not in _TL:
        f = get_font(font_spec, size)
        b = f.getbbox(txt, stroke_width=stroke)
        im = Image.new("RGBA", (b[2] - b[0] + 24, b[3] - b[1] + 24), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((12 - b[0], 12 - b[1]), txt, font=f, fill=fill, stroke_width=stroke, stroke_fill=sfill)
        _TL[k] = im
    return _TL[k]


def reveal(base, layer, cx, cy, p):
    p = cl(p)
    if p <= 0:
        return
    w = int(layer.width * p)
    if w <= 2:
        return
    part = layer.crop((0, 0, w, layer.height))
    if p < 0.99:
        a = np.array(part.getchannel("A"), dtype=np.float32)
        fe = min(60, w)
        a[:, w - fe:] *= np.linspace(1.0, 0.0, fe)[None, :]
        part.putalpha(Image.fromarray(a.astype(np.uint8)))
    base.alpha_composite(part, (int(cx - layer.width // 2), int(cy - layer.height // 2)))


def disc(base, cx, cy, r, col):
    if r <= 1:
        return
    ImageDraw.Draw(base).ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (255,))


def shade_bottom(base, a=185):
    g = np.linspace(0, 1, 780) ** 1.5
    al = (g * a).astype(np.uint8)
    lay = Image.new("RGBA", (W, 780), (10, 10, 14, 255))
    lay.putalpha(Image.fromarray(np.repeat(al[:, None], W, 1)))
    base.alpha_composite(lay, (0, H - 780))


def credit_veo(base, light=False):
    col = (70, 74, 84, 210) if light else (230, 232, 238, 195)
    ImageDraw.Draw(base).text((56, 162), "AI 動畫示意（Gemini Veo）", font=get_font(FONT_ZH_SANS, 22), fill=col)


def gold_circle(base, cx, cy, rx, ry, p):
    p = cl(p)
    if p <= 0:
        return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).arc(
        (cx - rx, cy - ry, cx + rx, cy + ry),
        start=-200, end=-200 + 360 * p,
        fill=GOLD + (255,), width=9,
    )
    base.alpha_composite(lay)


def stamp_badge(base, cx, cy, txt, p, col=INK, size=146):
    if p <= 0:
        return
    s = lerp(2.2, 1.0, eo(p))
    box = Image.new("RGBA", (size + 40, size + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(box)
    d.rounded_rectangle((20, 20, size + 20, size + 20), 14, fill=col + (240,), outline=GOLD + (255,), width=4)
    f = get_font(FONT_ZH_SERIF, int(size * 0.36))
    chars = list(txt)
    if len(chars) == 2:
        for k, ch in enumerate(chars):
            d.text((20 + size / 2, 20 + size * (0.31 + 0.38 * k)), ch, font=f, fill=COOL_WHITE, anchor="mm")
    else:
        d.text((20 + size / 2, 20 + size / 2), txt, font=f, fill=COOL_WHITE, anchor="mm")
    place(base, box, cx, cy, s, -8, min(1.0, p * 3.0))


# ---------- 冷色微光粒子 ----------
_RNG = random.Random(41)
_MOTES = [(_RNG.uniform(0, W), _RNG.uniform(0, H), _RNG.uniform(25, 65), _RNG.uniform(2.5, 6.5), _RNG.uniform(0.3, 0.85)) for _ in range(34)]

def particles(base, t, light):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    col = (95, 105, 130) if light else (210, 218, 236)
    for x0, y0, sp, r, a in _MOTES:
        y = (y0 - sp * t) % (H + 60) - 30
        x = (x0 + math.sin(t * 0.8 + y0 * 0.01) * 24) % W
        d.ellipse((x - r, y - r, x + r, y + r), fill=col + (int(44 * a),))
    base.alpha_composite(lay)


def chrome(base, light):
    col = (28, 32, 42, 220) if light else (236, 238, 242, 215)
    d = ImageDraw.Draw(base)
    f = get_font(FONT_ZH_SANS, 28)
    d.text((56, 104), "● 快門速度", font=f, fill=col)
    brand = "@jimframe"
    d.text((W - 56 - d.textlength(brand, font=f), 104), brand, font=f, fill=col)
    d.line((56, 150, W - 56, 150), fill=col[:3] + (85,), width=2)


def wrap_en(txt, f, maxw, d):
    out, cur = [], ""
    for w_ in txt.split(" "):
        nxt = (cur + " " + w_).strip()
        if d.textlength(nxt, font=f) > maxw and cur:
            out.append(cur)
            cur = w_
        else:
            cur = nxt
    if cur:
        out.append(cur)
    return out


def subtitle(base, idx, t, light):
    b = V2_BEATS[idx]
    lt = t - b["t0"]
    p = eo(prog(lt, 0.0, 0.32))
    if p <= 0:
        return
    zh = b["zh"]
    f = get_font(FONT_ZH_SANS, 46)
    lay = Image.new("RGBA", (W, 470), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    lines = wrap_zh(zh, f, 920, d)

    main = INK if light else WHITE
    hcol = INDIGO if light else GOLD
    stroke = 0 if light else 3

    mark = [False] * len(zh)
    for h in b.get("hl", []):
        k = zh.find(h)
        if k >= 0:
            for j in range(k, k + len(h)):
                mark[j] = True

    y = 0
    pos = 0
    for L in lines:
        x = (W - d.textlength(L, font=f)) / 2
        for ch in L:
            while pos < len(zh) and zh[pos] != ch:
                pos += 1
            c = hcol if (pos < len(zh) and mark[pos]) else main
            d.text((x, y), ch, font=f, fill=c, stroke_width=stroke, stroke_fill=(8, 8, 12, 210))
            x += d.textlength(ch, font=f)
            pos += 1
        y += 64

    if "zh2" in b:
        f2 = get_font(FONT_ZH_SANS, 34)
        z2 = b["zh2"]
        d.text(((W - d.textlength(z2, font=f2)) / 2, y + 6), z2, font=f2, fill=hcol)
        y += 48

    fe = get_font(FONT_SERIF_ITALIC, 30)
    ecol = SLATE if light else (216, 220, 228)
    for L in wrap_en(b["en"], fe, 920, d):
        d.text(((W - d.textlength(L, font=fe)) / 2, y + 6), L, font=fe, fill=ecol, stroke_width=0 if light else 2, stroke_fill=(8, 8, 12, 160))
        y += 38

    a = lay.getchannel("A").point(lambda v: int(v * p))
    lay.putalpha(a)
    base.alpha_composite(lay, (0, int(1395 + 24 * (1.0 - p))))


# ---------- 分場主畫面（對齊 mh64 水準） ----------
def render_scene_body(veo, idx, lt):
    if idx == 0:
        # 靛藍底＋深藍大圓＋英文書寫體＋大號襯線快門數字滾動（1/1000 → 1/4″）＋shutter Veo 紙卡掉入
        base = Image.new("RGBA", (W, H), INDIGO + (255,))
        disc(base, W // 2, 860, int(430 * eo(prog(lt, 0.05, 0.9))), (38, 52, 118))
        reveal(base, tl("Shutter Speed", FONT_SCRIPT, 138, GOLD + (255,)), W // 2, 265, eo(prog(lt, 0.05, 1.0)))

        # 數字滾動（1/1000 → 1/60 → 1/4″，只用卡片指定數字）
        stops = ["1/1000", "1/60", '1/4″']
        stop_txt = stops[min(2, int(prog(lt, 0.25, 1.85) * 3))]
        place(base, tl(stop_txt, FONT_ZH_SERIF, 168, COOL_WHITE + (255,)), W // 2, 435, alpha=prog(lt, 0.05, 0.3))

        card_im = veo.get_card("shutter", lt, card_h=680, aspect=0.82)
        y = lerp(-500, 920, back(prog(lt, 0.0, 0.72), 1.25))
        sc = lerp(1.0, 1.04, prog(lt, 0.72, 2.4))
        place(base, card_im, W // 2, y, sc, lerp(-9, -2.5, eo(prog(lt, 0.0, 0.85))))
        credit_veo(base, light=False)
        return base

    if idx == 1:
        # 冷灰白底＋靛藍大圓＋大號襯線 1/1000 · 1/60 · 2″＋shutter Veo 卡片滑入＋金線圈重點＋蓋章
        base = Image.new("RGBA", (W, H), COOL_WHITE + (255,))
        disc(base, W // 2, 880, int(390 * back(prog(lt, 0.05, 0.7), 1.15)), INDIGO)
        place(base, tl('1/1000 · 1/60 · 2″', FONT_ZH_SERIF, 96, INK + (255,)), W // 2, 310, alpha=prog(lt, 0.0, 0.3))
        reveal(base, tl("Open & Close", FONT_SCRIPT, 108, INDIGO + (255,)), W // 2, 435, eo(prog(lt, 0.25, 1.2)))

        card_im = veo.get_card("shutter", lt, card_h=640, aspect=0.84)
        y = lerp(H + 500, 895, back(prog(lt, 0.15, 0.85), 1.15))
        place(base, card_im, W // 2, y, lerp(1.0, 1.05, prog(lt, 0.85, 3.2)), lerp(8, 2.5, eo(prog(lt, 0.15, 0.95))))
        gold_circle(base, W // 2, 895, 250, 250, eo(prog(lt, 1.15, 1.85)))
        stamp_badge(base, W // 2 + 275, 1140, "睜眼", prog(lt, 2.0, 2.35), col=INK, size=144)
        credit_veo(base, light=True)
        return base

    if idx == 2:
        # 滿版 splash Veo 實拍感畫面＋大號襯線 1/1000＋Freeze 書寫體＋金線圈水花（對齊 mh64 S2/S3）
        base = veo.get_full("splash", lt).copy()
        shade_bottom(base, a=195)
        place(base, tl("1/1000", FONT_ZH_SERIF, 200, COOL_WHITE + (255,), 4, INK), W // 2, 345, lerp(1.25, 1.0, eo(prog(lt, 0.05, 0.45))), alpha=prog(lt, 0.05, 0.35))
        reveal(base, tl("Freeze", FONT_SCRIPT, 130, GOLD + (255,)), W // 2, 495, eo(prog(lt, 0.35, 1.25)))
        place(base, tl("約 1/1000 秒以上", FONT_ZH_SANS, 36, GOLD + (255,), 3, INK), W // 2, 575, alpha=prog(lt, 0.55, 0.95))
        gold_circle(base, W // 2, 920, 290, 230, eo(prog(lt, 1.35, 2.15)))
        credit_veo(base, light=False)
        return base

    if idx == 3:
        # 靛藍底＋waterfall 與 trails 兩張 Veo 紙卡錯落彈入＋大號襯線 1/4″＋Trails 書寫體＋金線掃光
        base = Image.new("RGBA", (W, H), INDIGO + (255,))
        disc(base, 720, 620, int(360 * eo(prog(lt, 0.05, 0.65))), (38, 52, 118))
        place(base, tl('1/4″', FONT_ZH_SERIF, 188, COOL_WHITE + (255,)), 260, 315, lerp(1.2, 1.0, eo(prog(lt, 0.05, 0.45))), alpha=prog(lt, 0.05, 0.3))
        reveal(base, tl("Trails", FONT_SCRIPT, 128, GOLD + (255,)), 720, 325, eo(prog(lt, 0.25, 1.15)))
        place(base, tl("約 1/4～幾秒（腳架）｜車軌通常好幾秒", FONT_ZH_SANS, 30, COOL_WHITE + (235,)), W // 2, 435, alpha=prog(lt, 0.35, 0.75))

        wf_card = veo.get_card("waterfall", lt, card_h=470, aspect=1.08)
        tr_card = veo.get_card("trails", lt, card_h=470, aspect=1.08)
        p1 = back(prog(lt, 0.10, 0.72), 1.35)
        p2 = back(prog(lt, 1.25, 1.88), 1.35)
        place(base, wf_card, lerp(-320, 360, p1), 710, rot=lerp(-14, -4.0, p1))
        place(base, tr_card, lerp(W + 320, 720, p2), 1045, rot=lerp(14, 4.0, p2))

        # 2.3s 金色掃光
        ps = prog(lt, 2.3, 3.0)
        if 0.0 < ps < 1.0:
            sx = int(lerp(-200, W + 200, eio(ps)))
            gl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(gl).polygon([(sx - 80, 460), (sx + 40, 460), (sx - 120, 1320), (sx - 240, 1320)], fill=GOLD + (75,))
            gl = gl.filter(ImageFilter.GaussianBlur(18))
            base = Image.alpha_composite(base, gl)
        credit_veo(base, light=False)
        return base

    if idx == 4:
        # 墨黑底＋大號襯線 1/50＋Hand-held 書寫體＋模擬手震模糊 Veo 卡片＋「手震」印章震動
        base = Image.new("RGBA", (W, H), INK + (255,))
        place(base, tl("1/50", FONT_ZH_SERIF, 210, COOL_WHITE + (255,)), W // 2, 325, lerp(1.35, 1.0, eo(prog(lt, 0.05, 0.45))), alpha=prog(lt, 0.05, 0.35))
        reveal(base, tl("Hand-held", FONT_SCRIPT, 118, GOLD + (255,)), W // 2, 470, eo(prog(lt, 0.25, 1.15)))
        place(base, tl("經驗法則：至少 1／焦距（50mm → 1/50 秒以上）", FONT_ZH_SANS, 30, COOL_WHITE + (225,)), W // 2, 555, alpha=prog(lt, 0.4, 0.8))

        raw_card = veo.get_card("trails", lt, card_h=600, aspect=0.92)
        # 逐漸失去銳利並晃動，直覺呈現手震糊掉
        blur_r = 1.5 + 4.5 * eo(prog(lt, 0.7, 1.8))
        shaky = raw_card.filter(ImageFilter.GaussianBlur(blur_r))
        wob_x = math.sin(lt * 26.0) * 14 * prog(lt, 0.65, 1.0)
        wob_r = math.sin(lt * 20.0) * 2.5 * prog(lt, 0.65, 1.0)
        p_in = back(prog(lt, 0.1, 0.7), 1.3)
        place(base, shaky, W // 2 + wob_x, lerp(H + 400, 935, p_in), rot=wob_r)
        stamp_badge(base, W // 2 + 250, 1145, "手震", prog(lt, 1.65, 2.0), col=INDIGO, size=144)
        credit_veo(base, light=False)
        return base

    # idx == 5：冷灰白底＋左右雙 Veo 紙卡（凍結 1/1000 vs 動感 1/4″）輕微擺動＋VS 圓章
    base = Image.new("RGBA", (W, H), COOL_WHITE + (255,))
    reveal(base, tl("Fast or Slow", FONT_SCRIPT, 130, INDIGO + (255,)), W // 2, 275, eo(prog(lt, 0.05, 0.95)))
    pa = back(prog(lt, 0.12, 0.72), 1.3)
    pb = back(prog(lt, 0.28, 0.88), 1.3)
    sway = math.sin(lt * 1.8) * 1.6

    fast_c = veo.get_card("splash", lt, card_h=540, aspect=0.72, margin=14)
    slow_c = veo.get_card("trails", lt, card_h=540, aspect=0.72, margin=14)
    place(base, fast_c, 295, lerp(H + 500, 775, pa), rot=-6 + sway)
    place(base, slow_c, 785, lerp(H + 500, 775, pb), rot=6 - sway)

    pv = prog(lt, 0.95, 1.25)
    if pv > 0:
        vs = Image.new("RGBA", (150, 150), (0, 0, 0, 0))
        ImageDraw.Draw(vs).ellipse((5, 5, 145, 145), fill=INDIGO + (255,), outline=GOLD + (255,), width=5)
        ImageDraw.Draw(vs).text((75, 75), "VS", font=get_font(FONT_SERIF_ITALIC, 58), fill=COOL_WHITE, anchor="mm")
        place(base, vs, W // 2, 775, back(pv, 2.2))

    # 兩張卡下方參數標籤膠囊
    for k, (txt, x) in enumerate([("約 1/1000+｜凍結", 295), ('約 1/4″~幾秒｜動感', 785)]):
        p = prog(lt, 1.2 + k * 0.18, 1.55 + k * 0.18)
        if p <= 0:
            continue
        ch = Image.new("RGBA", (380, 78), (0, 0, 0, 0))
        ImageDraw.Draw(ch).rounded_rectangle((4, 4, 376, 74), 35, fill=INK + (242,), outline=GOLD + (235,), width=3)
        ImageDraw.Draw(ch).text((190, 39), txt, font=get_font(FONT_ZH_SANS, 32), fill=COOL_WHITE, anchor="mm")
        place(base, ch, x, 1170, lerp(0.6, 1.0, back(p, 1.8)), alpha=p)

    credit_veo(base, light=True)
    return base


def apply_transition(prev_img, cur_img, idx, tp):
    p = eio(tp)
    if idx in (1, 5):
        r = int(math.hypot(W, H) * 0.65 * p)
        m = Image.new("L", (W, H), 0)
        ImageDraw.Draw(m).ellipse((W // 2 - r, 860 - r, W // 2 + r, 860 + r), fill=255)
        out = prev_img.copy()
        out.paste(cur_img, (0, 0), m)
        return out
    if idx == 2:
        # 推進穿越（對齊 mh64 S2）
        z = prev_img.resize((int(W * (1 + 1.4 * p)), int(H * (1 + 1.4 * p))), Image.BILINEAR)
        z = z.crop(((z.width - W) // 2, int((z.height - H) * 0.5), (z.width - W) // 2 + W, int((z.height - H) * 0.5) + H))
        z.putalpha(int(255 * (1.0 - p)))
        out = cur_img.copy()
        out.alpha_composite(z)
        return out
    if idx == 3:
        # 垂直色塊掃過＋金色邊條（對齊 mh64 S4/S6）
        y = int(H * p)
        out = prev_img.copy()
        out.paste(cur_img.crop((0, 0, W, y)), (0, 0))
        ImageDraw.Draw(out).rectangle((0, max(0, y - 18), W, y), fill=GOLD + (255,))
        return out
    # 左右開門
    half = int((W // 2) * p)
    out = cur_img.copy()
    out.paste(prev_img.crop((0, 0, W // 2, H)), (-half, 0))
    out.paste(prev_img.crop((W // 2, 0, W, H)), (W // 2 + half, 0))
    return out


# ---------- 音效合成 ----------
def build_audio_v2(wav_path):
    L = int(DUR * SR)
    out = np.zeros(L, dtype=np.float64)
    rng = np.random.default_rng(41)

    def add(t_sec, s, g):
        i = int(t_sec * SR)
        if i < 0:
            return
        seg = s[:max(0, L - i)]
        out[i:i + len(seg)] += seg * g

    def whoosh(d=0.42):
        n = int(d * SR)
        x = rng.standard_normal(n)
        t = np.linspace(0, 1, n)
        a = 0.02 + 0.24 * np.sin(np.pi * t) ** 2
        y = np.zeros(n)
        v1 = v2 = 0.0
        for k in range(n):
            v1 += a[k] * (x[k] - v1)
            v2 += a[k] * 0.3 * (x[k] - v2)
            y[k] = v1 - v2
        return y * (np.sin(np.pi * t) ** 1.5) * 2.8

    def pop():
        n = int(0.11 * SR)
        t = np.arange(n) / SR
        f = 880 * np.exp(-t * 28) + 290
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * env_ad(n, 0.002, 0.038)

    def thud():
        n = int(0.55 * SR)
        t = np.arange(n) / SR
        s = np.sin(2 * np.pi * (58 + 58 * np.exp(-t * 20)) * t) * env_ad(n, 0.003, 0.16)
        nz = lp1(rng.standard_normal(n), 0.09) * env_ad(n, 0.001, 0.028) * 2.6
        return s + nz

    def tick():
        n = int(0.03 * SR)
        return rng.standard_normal(n) * env_ad(n, 0.0005, 0.004) * 0.8

    def shimmer():
        n = int(1.0 * SR)
        t = np.arange(n) / SR
        y = np.zeros(n)
        for k, f in enumerate([1320, 1760, 2093, 2640]):
            st = int(k * 0.16 * SR)
            tt = t[:n - st]
            y[st:] += np.sin(2 * np.pi * f * tt) * np.exp(-tt * 3.0) * 0.24
        return y

    for b in V2_BEATS[1:]:
        add(b["t0"] - 0.04, whoosh(0.42), 0.36)
    for ts in [0.25, 0.80, 1.35]:
        add(ts, tick(), 0.28)
    for ts in [0.1, 2.55, 5.65, 9.10, 10.25, 12.70, 16.12, 16.28, 16.95]:
        add(ts, pop(), 0.32)
    for ts in [4.40, 14.25]:
        add(ts, thud(), 0.52)
    add(11.30, shimmer(), 0.24)
    write_wav(wav_path, out)


def render_v2(veo_dir, out_dir):
    clip_map = find_veo_clips(veo_dir)
    missing = [k for k in REQUIRED_CLIPS if k not in clip_map]
    if missing:
        print(f"[等待素材] Google Drive Veo 資料夾缺少以下片段：{', '.join(missing)}")
        print(f"  搜尋路徑：{veo_dir}")
        print(f"  已找到：{list(clip_map.keys())}")
        print("  依 T041 第二版要求，不以手繪圖示替代，請放入 4 支 Veo 影片後再執行。")
        return 2

    os.makedirs(TMP_OUT_DIR, exist_ok=True)
    os.makedirs(out_dir, exist_ok=True)

    veo = VeoBank(clip_map)
    tmp_wav = os.path.join(TMP_OUT_DIR, "jimframe-shutter-s1-v2.wav")
    tmp_mp4 = os.path.join(TMP_OUT_DIR, "jimframe-shutter-s1-v2.mp4")
    build_audio_v2(tmp_wav)

    end_frames = [render_scene_body(veo, i, b["t1"] - b["t0"]) for i, b in enumerate(V2_BEATS)]
    trans_d = 0.42

    def frames():
        for fi in range(N_FRAMES):
            t = fi / FPS
            idx = 0
            for i, b in enumerate(V2_BEATS):
                if b["t0"] <= t < b["t1"]:
                    idx = i
                    break
            else:
                idx = len(V2_BEATS) - 1
            b = V2_BEATS[idx]
            lt = t - b["t0"]
            cur = render_scene_body(veo, idx, lt)
            if idx > 0 and lt < trans_d:
                cur = apply_transition(end_frames[idx - 1], cur, idx, lt / trans_d)

            # 蓋章微震動
            sh = 0.0
            if idx == 1 and 2.0 <= lt < 2.28:
                sh = 12.0 * (1.0 - (lt - 2.0) / 0.28)
            elif idx == 4 and 1.65 <= lt < 1.93:
                sh = 14.0 * (1.0 - (lt - 1.65) / 0.28)
            if sh > 0.1:
                cur = cur.transform(
                    cur.size, Image.AFFINE,
                    (1, 0, math.sin(fi * 2.3) * sh, 0, 1, math.cos(fi * 1.7) * sh),
                    Image.BILINEAR, fillcolor=INK + (255,),
                )

            light = b["light"]
            particles(cur, t, light)
            chrome(cur, light)
            subtitle(cur, idx, t, light)
            yield cur

    print(f"[S1-v2] 渲染影片 ({N_FRAMES} 格) -> {tmp_mp4}")
    encode_video(frames(), tmp_wav, tmp_mp4)
    thumbs = extract_thumbnails(tmp_mp4, TMP_OUT_DIR, "jimframe-shutter-s1-v2", times=(1, 5, 10, 15))
    shutil.copy2(tmp_mp4, os.path.join(out_dir, "jimframe-shutter-s1-v2.mp4"))
    for th in thumbs:
        shutil.copy2(th, os.path.join(out_dir, os.path.basename(th)))
    print(f"[S1-v2] 完成並已存至：{out_dir}")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--veo-dir", default=DEFAULT_VEO_DIR)
    ap.add_argument("--out-dir", default=DEFAULT_OUT_DIR)
    ap.add_argument("--check", action="store_true", help="只檢查 4 支 Veo 素材是否齊全")
    args = ap.parse_args()

    if args.check:
        found = find_veo_clips(args.veo_dir)
        missing = [k for k in REQUIRED_CLIPS if k not in found]
        print("Veo 資料夾：", args.veo_dir)
        print("已找到：", found)
        print("尚缺：", missing)
        sys.exit(0 if not missing else 2)

    sys.exit(render_v2(args.veo_dir, args.out_dir))


if __name__ == "__main__":
    main()
