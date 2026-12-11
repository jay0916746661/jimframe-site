"""咖啡101 S1 紙卡故事動畫共用模組（2026-12-10）
沿用 drafts/s1-paper/reference_b2_05_render.py 的紙卡、印章、彈跳曲線、轉場基礎，
與 drafts/s1-guitar/gs_common.py 的字幕換行與渲染結構；
定義咖啡101專屬配色（濃縮黑、奶泡米白、焦糖、紅磚強調色、蛋黃金）、
咖啡豆與蒸氣背景粒子、以及蛋咖啡／手沖／地圖／日曆／打蛋器等矢量示意圖。
"""
import sys, os, math, random, json, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 's1-paper'))

import reference_b2_05_render as R
from reference_b2_05_render import (
    W, H, FPS, cl, pr, eo, eio, back, lerp, solid,
    tlayer, place, reveal, disc, paper, PA, WH, GD
)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

# ── 字型自動解析（支援 macOS 與 Linux）──
_FD = os.path.join(HERE, 'fonts') if os.path.isdir(os.path.join(HERE, 'fonts')) else os.path.join(HERE, '..', 's1-bubbletea', 'fonts')
GV = os.path.join(_FD, 'GreatVibes.ttf')
CI = os.path.join(_FD, 'CormorantIt.ttf')

def _pick_font(cands):
    for p in cands:
        p = os.path.expanduser(p)
        if os.path.exists(p):
            return p
    raise FileNotFoundError(f'找不到可用字型：{cands}')

SANS = _pick_font([
    '~/Library/Fonts/NotoSansCJKtc-Bold.otf',
    '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',
    '/System/Library/Fonts/STHeiti Medium.ttc',
])
BLK = _pick_font([
    '~/Library/Fonts/NotoSansCJKtc-Black.otf',
    '/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',
    '~/Library/Fonts/NotoSansCJKtc-Bold.otf',
])
SER = _pick_font([
    '~/Library/Fonts/NotoSerifCJKtc-Black.otf',
    '/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc',
    '/System/Library/Fonts/Supplemental/Songti.ttc',
])
IT = _pick_font([
    CI,
    '~/Library/Fonts/Lora-Italic[wght].ttf',
    '/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf',
])

# 覆寫 reference_b2_05_render 的字型常數與快取函式，確保 macOS/Linux 一致
R.SANS, R.BLK, R.SER, R.IT = SANS, BLK, SER, IT
_f_cache = {}
def font(p, s):
    k = (p, int(s))
    if k not in _f_cache:
        try:
            _f_cache[k] = ImageFont.truetype(p, int(s), index=3) if p.endswith('.ttc') else ImageFont.truetype(p, int(s))
        except Exception:
            _f_cache[k] = ImageFont.truetype(p, int(s))
    return _f_cache[k]
R.font = font

_tc_cache = {}
def TL_(txt, p, s, fill, stroke=0, sf=(0, 0, 0)):
    k = (txt, p, int(s), fill, stroke, sf)
    if k not in _tc_cache:
        _tc_cache[k] = tlayer(txt, font(p, s), fill, stroke, sf)
    return _tc_cache[k]
R.TL_ = TL_

# ── 咖啡101 配色（濃縮黑、奶泡米白、焦糖、紅磚強調色、蛋黃金）──
ESPRESSO   = (36, 22, 16)    # 濃縮黑 #241610（深底）
ROAST      = (68, 40, 26)    # 深焙棕 #44281A（深底）
FOAM       = (242, 232, 214) # 奶泡米白 #F2E8D6（淺底）
CARAMEL    = (188, 114, 52)  # 焦糖 #BC7234（暖底）
TERRACOTTA = (166, 46, 34)   # 紅磚強調色 #A62E22（深強調底）
YOLK       = (242, 188, 66)  # 蛋黃金 #F2BC42（亮點與高亮）
CREAM      = (251, 246, 236) # 紙卡米白 #FBF6EC
INK        = (28, 18, 12)    # 深墨棕 #1C120C
CREAM_DARK = (224, 206, 178) # 淺底大圓色塊

DISC_COL = {
    ESPRESSO:   (62, 38, 26),
    ROAST:      (96, 58, 36),
    FOAM:       (224, 206, 178),
    CARAMEL:    (156, 86, 34),
    TERRACOTTA: (132, 32, 24),
}

# ── 字幕換行（數字與英文不拆、標點不放行首、避免孤字）──
def _wrap1(txt, f, mw, d):
    toks = re.findall(r'[0-9A-Za-z.,&\'’]+|.', txt)
    out, cur = [], ''
    for tk in toks:
        if d.textlength(cur + tk, font=f) > mw and cur.strip() and tk not in '，。、；：！？）」』〉》':
            out.append(cur)
            cur = tk.lstrip()
        else:
            cur += tk
    if cur:
        out.append(cur)
    return out

def _wrap(txt, f, mw, d):
    out = _wrap1(txt, f, mw, d)
    w = mw
    while len(out) > 1 and len(out[-1]) <= 3 and w > mw * .72:
        w -= 36
        o2 = _wrap1(txt, f, w, d)
        if len(o2) == len(out):
            out = o2
    return out
R.wrap = _wrap

# ── 基礎視覺元件 ──
def script(txt, col, size=106):
    return TL_(txt, GV, size, col)

def italic_tag(txt, col, size=44):
    return TL_(txt, IT, size, col)

def pill(txt, bg_col=ESPRESSO, fg_col=WH, size=42):
    f = font(SANS, size)
    b = f.getbbox(txt)
    w = b[2] - b[0] + 74
    h = size + 44
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=bg_col + (255,))
    d.text((w / 2, h / 2), txt, font=f, fill=fg_col, anchor='mm')
    return im

def stamp(base, cx, cy, txt, p, col=TERRACOTTA, size=180, angle=-7):
    if p <= 0:
        return
    s = lerp(2.3, 1.0, eo(p))
    f = font(BLK, int(size * .5))
    b = f.getbbox(txt)
    w = b[2] - b[0] + 84
    h = b[3] - b[1] + 58
    box = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(box)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=col + (242,), outline=CREAM + (220,), width=5)
    d.text((w / 2, h / 2), txt, font=f, fill=WH, anchor='mm')
    place(base, box, cx, cy, s, angle, min(1.0, p * 3.2))

def circle_draw(b, cx, cy, rx, ry, p, col=TERRACOTTA, w=10):
    if p <= 0:
        return
    d = ImageDraw.Draw(b)
    n = int(80 * cl(p))
    pts = [
        (cx + rx * math.cos(-1.9 + 6.5 * k / 80) * (1 + .035 * math.sin(k * .4)),
         cy + ry * math.sin(-1.9 + 6.5 * k / 80))
        for k in range(n + 1)
    ]
    if len(pts) > 1:
        d.line(pts, fill=col, width=w, joint='curve')

def strike_line(b, x0, y0, x1, y1, p, col=TERRACOTTA, w=20):
    if p <= 0:
        return
    q = eo(cl(p))
    ImageDraw.Draw(b).line((x0, y0, x0 + (x1 - x0) * q, y0 + (y1 - y0) * q), fill=col, width=w)

def num_roll(b, v0, v1, p, x, y, col, size=176, suffix='', fmt='{:,}'):
    v = int(lerp(v0, v1, eo(cl(p))))
    place(b, TL_(fmt.format(v) + suffix, SER, size, col), x, y, 1.0, 0, min(1.0, p * 4))

def card_frame(im, pad=18, col=CREAM, rad=24):
    """把任意圖層包成 S1 紙卡（米白紙邊＋柔陰影）。"""
    w, h = im.width + 2 * pad, im.height + 2 * pad
    c = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w - 1, h - 1), rad, fill=col + (255,))
    c.alpha_composite(im, (pad, pad))
    sh = Image.new('RGBA', (w + 120, h + 120), (0, 0, 0, 0))
    m = Image.new('L', (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), rad, fill=125)
    sh.paste((0, 0, 0, 255), (60, 76), m)
    sh = sh.filter(ImageFilter.GaussianBlur(22))
    sh.alpha_composite(c, (60, 60))
    return sh

# ── 背景粒子：咖啡豆＋上升蒸氣 ──
def _draw_bean(d, cx, cy, rx, ry, ang, col_fill, col_line):
    pts = []
    ca, sa = math.cos(ang), math.sin(ang)
    for k in range(24):
        th = 2 * math.pi * k / 24
        lx, ly = rx * math.cos(th), ry * math.sin(th)
        pts.append((cx + lx * ca - ly * sa, cy + lx * sa + ly * ca))
    d.polygon(pts, fill=col_fill)
    seam = []
    for k in range(9):
        u = -0.78 + 1.56 * k / 8
        lx = u * rx
        ly = math.sin(u * math.pi) * ry * 0.22
        seam.append((cx + lx * ca - ly * sa, cy + lx * sa + ly * ca))
    d.line(seam, fill=col_line, width=2)

def coffee_bg(col, t, seed=17):
    b = solid(col)
    light = sum(col) > 500
    r = random.Random(seed)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    bean_fill = (128, 86, 54, 46) if light else (255, 232, 200, 26)
    bean_seam = (92, 58, 34, 65) if light else (36, 22, 16, 48)
    steam_col = (140, 102, 68, 34) if light else (255, 240, 215, 22)

    # 14 顆緩慢漂浮旋轉的咖啡豆
    for k in range(14):
        x0 = r.random() * W
        sp = 16 + r.random() * 28
        y = (r.random() * (H + 160) - t * sp) % (H + 160) - 80
        x = x0 + math.sin(t * 0.7 + k) * 18
        rx = 16 + r.random() * 14
        ry = rx * 0.68
        ang = r.random() * 6.28 + t * (0.25 if k % 2 == 0 else -0.22)
        _draw_bean(d, x, y, rx, ry, ang, bean_fill, bean_seam)

    # 6 縷淡淡上升的熱蒸氣波浪
    for k in range(6):
        bx = 110 + k * 172 + (k % 2) * 24
        y_base = (H + 240 - ((t * (38 + k * 5) + k * 310) % (H + 460)))
        pts = []
        for j in range(18):
            yy = y_base - j * 16
            xx = bx + math.sin(j * 0.45 + t * 2.2 + k) * 16
            pts.append((xx, yy))
        d.line(pts, fill=steam_col, width=4)

    b.alpha_composite(lay)
    return b

# ── 咖啡101 專屬矢量示意圖 ──
def egg_coffee_cup(foam_p=1.0, pour_p=0.0, steam_t=0.0, scale=1.0, dark_cup=False):
    """越南蛋咖啡杯：透明杯身、深黑熱咖啡、上層金黃綿密蛋黃奶泡與上升蒸氣。"""
    w, h = int(420 * scale), int(480 * scale)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx = w * 0.47
    top_y = h * 0.28
    bot_y = h * 0.84
    tw = w * 0.52
    bw = w * 0.38

    # 熱蒸氣
    for k, dx in enumerate((-0.14, 0.0, 0.14)):
        pts = []
        for j in range(14):
            yy = top_y - 18 * scale - j * 7.5 * scale
            xx = cx + dx * w + math.sin(j * 0.55 + steam_t * 3.6 + k * 1.4) * 10 * scale
            pts.append((xx, yy))
        d.line(pts, fill=(255, 245, 225, 130) if dark_cup else (160, 120, 82, 120), width=max(2, int(5 * scale)))

    # 杯耳
    hx0 = cx + tw * 0.46
    hy0 = top_y + (bot_y - top_y) * 0.16
    hy1 = top_y + (bot_y - top_y) * 0.68
    d.arc((hx0 - 30 * scale, hy0, hx0 + 62 * scale, hy1), -90, 90,
          fill=(235, 225, 210, 235) if dark_cup else (92, 62, 42, 235), width=max(4, int(14 * scale)))

    # 碟子
    d.ellipse((cx - bw * 0.82, bot_y - 10 * scale, cx + bw * 0.82, bot_y + 28 * scale),
              fill=(210, 194, 172, 240))
    d.ellipse((cx - bw * 0.56, bot_y - 2 * scale, cx + bw * 0.56, bot_y + 18 * scale),
              fill=(178, 160, 138, 220))

    # 杯身梯形插值
    def xl(y): return cx - lerp(tw / 2, bw / 2, (y - top_y) / (bot_y - top_y))
    def xr(y): return cx + lerp(tw / 2, bw / 2, (y - top_y) / (bot_y - top_y))

    # 玻璃杯底色
    d.polygon([(xl(top_y), top_y), (xr(top_y), top_y), (xr(bot_y), bot_y), (xl(bot_y), bot_y)],
              fill=(255, 250, 242, 55))

    # 下層：熱越南黑咖啡
    cof_y = top_y + (bot_y - top_y) * 0.44
    d.polygon([(xl(cof_y), cof_y), (xr(cof_y), cof_y), (xr(bot_y - 6 * scale), bot_y - 6 * scale), (xl(bot_y - 6 * scale), bot_y - 6 * scale)],
              fill=(42, 22, 14, 255))
    # 咖啡表層焦糖光澤
    d.rectangle((xl(cof_y) + 6 * scale, cof_y, xr(cof_y) - 6 * scale, cof_y + 10 * scale), fill=(88, 48, 24, 255))

    # 上層：金黃蛋黃奶泡（foam_p 0→1 長高）
    fp = eo(cl(foam_p))
    if fp > 0.01:
        fh = (cof_y - top_y) * 0.94 * fp
        fy = cof_y - fh
        d.polygon([(xl(fy), fy), (xr(fy), fy), (xr(cof_y + 4 * scale), cof_y + 4 * scale), (xl(cof_y + 4 * scale), cof_y + 4 * scale)],
                  fill=(248, 214, 126, 255))
        # 頂部圓潤奶蓋弧
        d.ellipse((xl(fy), fy - 18 * scale * fp, xr(fy), fy + 22 * scale * fp), fill=(252, 224, 148, 255))
        # 細緻微泡與可可粉點點
        rr = random.Random(42)
        for _ in range(int(48 * fp)):
            yy = fy + rr.random() * max(1, fh)
            xx = xl(yy) + 12 * scale + rr.random() * max(1, xr(yy) - xl(yy) - 24 * scale)
            rad = (2.5 + rr.random() * 4.5) * scale
            d.ellipse((xx - rad, yy - rad, xx + rad, yy + rad), fill=(238, 190, 88, 180))
        for _ in range(int(26 * fp)):
            xx = xl(fy) + 26 * scale + rr.random() * max(1, xr(fy) - xl(fy) - 52 * scale)
            yy = fy - 8 * scale + rr.random() * 16 * scale
            rad = (1.8 + rr.random() * 2.5) * scale
            d.ellipse((xx - rad, yy - rad, xx + rad, yy + rad), fill=(112, 66, 36, 170))

    # 若正在淋下奶泡（pour_p > 0）
    if pour_p > 0.01:
        py0 = top_y - 110 * scale
        py1 = cof_y - (cof_y - top_y) * 0.85 * fp
        pw = 18 * scale * math.sin(cl(pour_p) * math.pi)
        if pw > 1:
            d.rounded_rectangle((cx - pw, py0, cx + pw, py1), int(pw), fill=(248, 210, 118, 240))

    # 杯身輪廓＋高光
    outline_c = (255, 250, 240, 235) if dark_cup else (72, 46, 30, 235)
    d.polygon([(xl(top_y), top_y), (xr(top_y), top_y), (xr(bot_y), bot_y), (xl(bot_y), bot_y)],
              outline=outline_c, width=max(3, int(7 * scale)))
    d.line((xl(top_y + 24 * scale) + 14 * scale, top_y + 24 * scale,
            xl(bot_y - 24 * scale) + 14 * scale, bot_y - 24 * scale),
           fill=(255, 255, 255, 115), width=max(2, int(6 * scale)))
    return im

def yolk_bowl_card(whip_p=0.0, t=0.0):
    """不鏽鋼碗裡的生蛋黃＋煉乳＋糖，whip_p 0→1 打發成綿密奶泡。"""
    w, h = 500, 400
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 24, fill=CREAM + (255,))
    cx, cy = w // 2, 235

    # 碗底陰影
    d.ellipse((cx - 150, cy + 78, cx + 150, cy + 114), fill=(210, 195, 174, 255))
    # 碗身（半圓弧）
    d.pieslice((cx - 165, cy - 115, cx + 165, cy + 100), 0, 180, fill=(72, 52, 40, 255))
    d.ellipse((cx - 165, cy - 46, cx + 165, cy + 28), fill=(96, 72, 56, 255))

    # 碗內液體顏色從深橘蛋黃 → 綿密淡金奶泡
    wp = eo(cl(whip_p))
    fill_c = (
        int(lerp(242, 252, wp)),
        int(lerp(166, 224, wp)),
        int(lerp(36, 148, wp)),
        255
    )
    lift = int(28 * wp)
    d.ellipse((cx - 146, cy - 38 - lift, cx + 146, cy + 22), fill=fill_c)

    if wp < 0.45:
        # 明顯的生蛋黃圓頂
        a = int(255 * (1 - wp / 0.45))
        d.ellipse((cx - 64, cy - 42, cx + 64, cy + 16), fill=(244, 154, 24, a))
        d.ellipse((cx - 32, cy - 30, cx - 8, cy - 14), fill=(255, 236, 180, a))
    else:
        # 打發後的螺旋奶蓋與氣泡
        r = random.Random(9)
        for k in range(36):
            ang = k * 0.45 + t * 6.0
            rad = (k / 36) * 115
            px = cx + math.cos(ang) * rad
            py = cy - 12 - lift * 0.5 + math.sin(ang) * rad * 0.28
            s = 4 + (k % 4) * 2
            d.ellipse((px - s, py - s, px + s, py + s), fill=(255, 242, 198, 200))

    # 標籤字
    lab = '綿密蛋黃奶蓋' if wp > 0.6 else '生蛋黃'
    f = font(SANS, 34)
    d.text((cx, 54), lab, font=f, fill=ESPRESSO, anchor='mm')
    return card_frame(im, pad=12)

def whisk_icon(t=0.0, spin=1.0, scale=1.0):
    """打蛋器示意圖：握把＋金屬線圈，spin > 0 時高速震動旋轉。"""
    w, h = int(220 * scale), int(460 * scale)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx = w / 2
    vib = math.sin(t * 58) * 9 * spin * scale
    # 握把
    d.rounded_rectangle((cx - 20 * scale, 18 * scale, cx + 20 * scale, 188 * scale),
                        int(18 * scale), fill=ESPRESSO + (255,))
    d.rounded_rectangle((cx - 12 * scale, 34 * scale, cx - 4 * scale, 168 * scale),
                        int(4 * scale), fill=(120, 82, 58, 180))
    # 金屬環
    d.rectangle((cx - 18 * scale, 182 * scale, cx + 18 * scale, 208 * scale), fill=(195, 190, 182, 255))
    # 5 條打蛋金屬線圈
    for k in (-2, -1, 0, 1, 2):
        rx = (24 + abs(k) * 20) * scale
        off = k * 6 * scale + vib * (0.4 + 0.2 * abs(k))
        d.ellipse((cx - rx + off, 200 * scale, cx + rx + off, 432 * scale),
                  outline=(175, 170, 162, 240), width=max(2, int(5 * scale)))
    # 高速動態殘影線
    if spin > 0.2:
        for k in range(3):
            yy = (290 + k * 42) * scale
            dx = (78 + k * 8) * scale
            d.arc((cx - dx, yy - 16 * scale, cx + dx, yy + 16 * scale), 15, 165,
                  fill=YOLK + (200,), width=max(2, int(5 * scale)))
    return im

def vietnam_map_card(p=1.0, show_hanoi=True, w=500, h=640):
    """越南 S 形國土地圖紙卡＋河內紅點脈衝定位（純矢量，無外部地圖圖資）。"""
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 24, fill=CREAM + (255,))

    # 淡海面底框
    d.rounded_rectangle((22, 22, w - 22, h - 22), 18, fill=(230, 224, 210, 255))
    # 經緯格線
    for gx in range(70, w - 30, 75):
        d.line((gx, 26, gx, h - 26), fill=(210, 202, 186, 160), width=2)
    for gy in range(70, h - 30, 75):
        d.line((26, gy, w - 26, gy), fill=(210, 202, 186, 160), width=2)

    # 越南簡化 S 形輪廓（經度 102~110, 緯度 8.5~23.4 映射到畫布）
    vn_geo = [
        (102.2, 22.4), (103.8, 22.9), (105.4, 23.3), (106.8, 22.8), (108.0, 21.6),
        (106.8, 20.8), (106.0, 20.1), (105.8, 19.2), (106.5, 17.8), (107.6, 16.5),
        (108.6, 15.6), (109.2, 13.8), (109.3, 12.2), (108.6, 11.0), (107.2, 10.4),
        (106.4, 9.6),  (105.1, 8.6),  (104.5, 9.5),  (104.9, 10.5), (106.0, 11.4),
        (107.5, 12.2), (107.6, 14.2), (106.8, 16.2), (105.4, 17.8), (104.4, 19.2),
        (104.8, 20.6), (103.2, 21.3)
    ]
    def proj(lon, lat):
        x = 64 + (lon - 101.8) / (110.2 - 101.8) * (w - 128)
        y = h - 60 - (lat - 8.0) / (24.0 - 8.0) * (h - 120)
        return (x, y)

    pts = [proj(lo, la) for lo, la in vn_geo]
    d.polygon(pts, fill=(138, 152, 118, 255), outline=(74, 88, 60, 255))

    # 國家名稱
    d.text((w - 135, h - 108), 'VIETNAM', font=font(IT, 30), fill=(92, 82, 68, 210), anchor='mm')

    # 河內紅點定位（105.85, 21.03）
    if show_hanoi and p > 0:
        hx, hy = proj(105.85, 21.03)
        q = eo(cl(p))
        for k in range(2):
            rr = (18 + ((p * 2.2 + k * 0.5) % 1.0) * 44) * q
            al = int(200 * (1 - ((p * 2.2 + k * 0.5) % 1.0)))
            d.ellipse((hx - rr, hy - rr, hx + rr, hy + rr), outline=TERRACOTTA + (al,), width=5)
        r0 = 15 * back(min(1.0, p * 1.6))
        d.ellipse((hx - r0, hy - r0, hx + r0, hy + r0), fill=TERRACOTTA + (255,), outline=WH + (255,), width=4)
        # 河內標籤（確保在卡片寬度內不被裁切）
        if p > 0.25:
            tag_p = eo(pr(p, 0.25, 0.75))
            pl = pill('河內', TERRACOTTA, WH, 30)
            tx = min(w - pl.width - 28, int(hx + 22))
            ty = max(28, int(hy - pl.height // 2 - 8 * (1 - tag_p)))
            im.alpha_composite(pl, (tx, ty))

    return card_frame(im, pad=12)

def calendar_1946_card(p=1.0, w=540, h=520):
    """1946 復古撕頁日曆紙卡：數字從 1900 滾動定格至 1946。"""
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 26, fill=CREAM + (255,))
    # 紅磚頂條
    d.rounded_rectangle((0, 0, w - 1, 130), 26, fill=TERRACOTTA + (255,))
    d.rectangle((0, 96, w - 1, 130), fill=TERRACOTTA + (255,))
    # 活頁孔與金屬環
    for hx in (135, w - 135):
        d.ellipse((hx - 20, 42, hx + 20, 82), fill=ESPRESSO + (255,))
        d.rounded_rectangle((hx - 9, 10, hx + 9, 64), 8, fill=(224, 214, 196, 255))
    d.text((w / 2, 74), 'HANOI', font=font(SANS, 34), fill=CREAM, anchor='mm')

    # 年份滾動（只停在口白說的 1946）
    yr = int(lerp(1900, 1946, eo(cl(p))))
    d.text((w / 2, 290), str(yr), font=font(SER, 178), fill=ESPRESSO, anchor='mm')
    # 虛線撕頁線
    for x in range(36, w - 36, 22):
        d.line((x, 424, x + 12, 424), fill=(180, 166, 146, 255), width=3)
    d.text((w / 2, 466), '西元 1946 年左右', font=font(SANS, 32), fill=(120, 92, 68), anchor='mm')
    return card_frame(im, pad=12)

def milk_shortage_card(strike_p=0.0):
    """鮮奶瓶紙卡：液面偏低＋紅色大斜線劃掉（表現鮮奶短缺）。"""
    w, h = 400, 460
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 24, fill=CREAM + (255,))
    cx = w // 2
    # 奶瓶輪廓
    bottle = [
        (cx - 34, 72), (cx + 34, 72), (cx + 34, 126),
        (cx + 82, 186), (cx + 82, 346), (cx - 82, 346),
        (cx - 82, 186), (cx - 34, 126)
    ]
    d.polygon(bottle, fill=(236, 234, 228, 255), outline=ESPRESSO + (220,), width=6)
    # 瓶蓋
    d.rounded_rectangle((cx - 42, 54, cx + 42, 78), 8, fill=CARAMEL + (255,))
    # 僅剩底部一點點鮮奶
    d.rectangle((cx - 76, 306, cx + 76, 340), fill=(255, 255, 255, 255))
    d.text((cx, 252), 'MILK', font=font(SANS, 34), fill=(160, 148, 134), anchor='mm')
    d.text((cx, 404), '鮮奶嚴重短缺', font=font(SANS, 34), fill=TERRACOTTA, anchor='mm')

    if strike_p > 0:
        q = eo(cl(strike_p))
        d.line((74, 86, 74 + (w - 148) * q, 86 + 276 * q), fill=TERRACOTTA + (240,), width=18)
        if strike_p > 0.45:
            q2 = eo(pr(strike_p, 0.45, 1.0))
            d.line((w - 74, 86, w - 74 - (w - 148) * q2, 86 + 276 * q2), fill=TERRACOTTA + (240,), width=18)
    return card_frame(im, pad=12)

def bartender_card(p=1.0):
    """飯店調酒師名牌紙卡：領結剪影＋阮文講（嚴格只用口白資訊）。"""
    w, h = 560, 440
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 24, fill=CREAM + (255,))
    d.rounded_rectangle((18, 18, w - 18, h - 18), 16, outline=CARAMEL + (210,), width=4)

    # 調酒師頭肩剪影＋紅磚色領結
    cx, cy = 155, 215
    d.ellipse((cx - 46, cy - 102, cx + 46, cy - 10), fill=ESPRESSO + (255,))
    d.pieslice((cx - 82, cy + 4, cx + 82, cy + 160), 180, 360, fill=ESPRESSO + (255,))
    # 白色襯衫 V 領
    d.polygon([(cx - 26, cy + 8), (cx + 26, cy + 8), (cx, cy + 56)], fill=WH + (255,))
    # 領結
    d.polygon([(cx - 28, cy + 8), (cx, cy + 20), (cx - 28, cy + 32)], fill=TERRACOTTA + (255,))
    d.polygon([(cx + 28, cy + 8), (cx, cy + 20), (cx + 28, cy + 32)], fill=TERRACOTTA + (255,))
    d.ellipse((cx - 7, cy + 13, cx + 7, cy + 27), fill=YOLK + (255,))

    # 右側姓名與職稱
    d.text((385, 148), '阮文講', font=font(SER, 78), fill=ESPRESSO, anchor='mm')
    d.line((272, 206, 500, 206), fill=CARAMEL + (200,), width=4)
    d.text((385, 258), '飯店調酒師', font=font(SANS, 42), fill=TERRACOTTA, anchor='mm')
    d.text((385, 318), 'Hotel Bartender', font=font(IT, 34), fill=(116, 86, 62), anchor='mm')
    return card_frame(im, pad=12)

def dessert_card(kind='tiramisu', p=1.0):
    """甜點口感對照紙卡：卡士達醬 / 液態提拉米蘇。"""
    w, h = 420, 440
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 24, fill=CREAM + (255,))
    cx = w // 2
    q = eo(cl(p))

    if kind == 'custard':
        # 卡士達布丁／融化卡士達醬碗
        d.ellipse((cx - 125, 260, cx + 125, 326), fill=(195, 175, 152, 255))
        d.pieslice((cx - 110, 150, cx + 110, 304), 0, 180, fill=(246, 206, 102, 255))
        d.ellipse((cx - 110, 186, cx + 110, 246), fill=(252, 224, 142, 255))
        # 焦糖淋醬垂墜
        for k, dx in enumerate((-62, -16, 28, 66)):
            lh = int((34 + (k % 2) * 24) * q)
            d.rounded_rectangle((cx + dx - 14, 196, cx + dx + 14, 196 + lh), 12, fill=(154, 78, 28, 255))
        d.ellipse((cx - 98, 178, cx + 98, 224), fill=(154, 78, 28, 255))
        d.text((cx, 376), '融化的卡士達醬', font=font(SANS, 36), fill=ESPRESSO, anchor='mm')
    else:
        # 提拉米蘇分層杯
        bx0, bx1, by0, by1 = cx - 108, cx + 108, 106, 310
        layers = [
            (256, 304, (54, 30, 18)),    # 濃縮咖啡浸潤層
            (212, 256, (248, 224, 166)), # 馬斯卡彭奶霜
            (176, 212, (74, 42, 24)),    # 咖啡層
            (126, 176, (252, 232, 182)), # 上層奶霜
            (114, 128, (96, 54, 28)),    # 可可粉
        ]
        for idx, (y0, y1, c) in enumerate(layers):
            if q * len(layers) > idx * 0.7:
                d.rectangle((bx0 + 10, y0, bx1 - 10, y1), fill=c + (255,))
        d.rounded_rectangle((bx0, by0, bx1, by1), 16, outline=ESPRESSO + (220,), width=6)
        d.text((cx, 376), '液態提拉米蘇', font=font(SANS, 36), fill=ESPRESSO, anchor='mm')
    return card_frame(im, pad=12)

def cafe_shop_card(p=1.0):
    """小咖啡店雨棚示意卡（不寫任何店名），p 0→1 逐件搭起來。"""
    w, h = 520, 460
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 24, fill=CREAM + (255,))
    parts = [
        lambda: d.rounded_rectangle((74, 170, w - 74, 386), 12, fill=(228, 212, 186, 255), outline=ESPRESSO + (220,), width=5),
        lambda: d.rectangle((108, 226, 246, 344), fill=(96, 62, 38, 255)),
        lambda: d.rounded_rectangle((286, 224, 404, 386), 10, fill=CARAMEL + (255,), outline=ESPRESSO + (220,), width=4),
        lambda: [d.polygon([(56 + k * 82, 114), (138 + k * 82, 114), (138 + k * 82, 176), (56 + k * 82, 176)],
                           fill=(TERRACOTTA if k % 2 == 0 else CREAM) + (255,)) for k in range(5)],
        lambda: d.ellipse((372, 304, 388, 320), fill=YOLK + (255,)),
        lambda: d.text((w / 2, 74), '自己的咖啡店', font=font(SANS, 38), fill=ESPRESSO, anchor='mm'),
    ]
    for k, fn in enumerate(parts):
        if p * len(parts) > k:
            fn()
    return card_frame(im, pad=12)

def ingredient_card(title, sub, icon_kind, col_acc=YOLK):
    """三種材料小紙卡：蛋黃 / 煉乳 / 一點糖。"""
    w, h = 280, 320
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 22, fill=CREAM + (255,))
    cx = w // 2
    if icon_kind == 'yolk':
        d.ellipse((cx - 64, 58, cx + 64, 186), fill=(246, 176, 38, 255))
        d.ellipse((cx - 32, 82, cx - 8, 106), fill=(255, 240, 190, 230))
    elif icon_kind == 'milk':
        d.rounded_rectangle((cx - 48, 62, cx + 48, 186), 14, fill=(224, 216, 200, 255), outline=ESPRESSO + (210,), width=5)
        d.rectangle((cx - 44, 104, cx + 44, 152), fill=TERRACOTTA + (235,))
        d.ellipse((cx - 48, 52, cx + 48, 76), fill=(240, 234, 224, 255), outline=ESPRESSO + (210,), width=4)
    else:
        for dx, dy in ((-32, 148), (0, 148), (32, 148), (-16, 114), (16, 114), (0, 80)):
            d.rounded_rectangle((cx + dx - 18, dy - 16, cx + dx + 18, dy + 16), 5,
                                fill=(255, 255, 255, 255), outline=(196, 184, 166, 255), width=3)
    d.text((cx, 236), title, font=font(BLK, 42), fill=ESPRESSO, anchor='mm')
    d.text((cx, 282), sub, font=font(IT, 28), fill=(120, 92, 68), anchor='mm')
    return card_frame(im, pad=10)

# ── 轉場效果（有動機的多樣轉場）──
def apply_transition(prev, base, lt, mode='circle', dur=0.38):
    p = eio(cl(lt / dur))
    if mode == 'circle':
        r = int(lerp(0, 1420, p))
        m = Image.new('L', (W, H), 0)
        ImageDraw.Draw(m).ellipse((540 - r, 960 - r, 540 + r, 960 + r), fill=255)
        prev.paste(base, (0, 0), m)
        return prev
    elif mode == 'wipe_r':
        x = int(lerp(0, W, p))
        m = Image.new('L', (W, H), 0)
        ImageDraw.Draw(m).rectangle((0, 0, x, H), fill=255)
        prev.paste(base, (0, 0), m)
        return prev
    elif mode == 'split':
        hw = int(lerp(0, W // 2 + 2, p))
        m = Image.new('L', (W, H), 0)
        ImageDraw.Draw(m).rectangle((W // 2 - hw, 0, W // 2 + hw, H), fill=255)
        prev.paste(base, (0, 0), m)
        return prev
    elif mode == 'wipe_up':
        y = int(lerp(H, 0, p))
        m = Image.new('L', (W, H), 0)
        ImageDraw.Draw(m).rectangle((0, y, W, H), fill=255)
        prev.paste(base, (0, 0), m)
        return prev
    return base

# ── 頂欄與 clauses 級雙語字幕 ──
def draw_chrome(base, title, light):
    col = (44, 28, 18, 225) if light else (255, 248, 238, 220)
    d = ImageDraw.Draw(base)
    f = font(SANS, 28)
    d.text((56, 102), '● ' + title, font=f, fill=col)
    d.text((W - 56 - d.textlength('咖啡101', font=f), 102), '咖啡101', font=f, fill=col)
    d.line((56, 148, W - 56, 148), fill=col[:3] + (95,), width=2)

def draw_clause_subtitle(base, clauses, t, light):
    idx = 0
    for k, c in enumerate(clauses):
        if c['st'] <= t:
            idx = k
        else:
            break
    c = clauses[idx]
    lt = max(0.0, t - c['st'])
    p = eo(pr(lt, 0.0, 0.25))
    if p <= 0.01:
        return
    zh, en, hl = c['zh'], c['en'], c.get('hl', [])
    f = font(SANS, 54)
    lay = Image.new('RGBA', (W, 350), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    main = INK if light else WH
    hc = TERRACOTTA if light else YOLK
    st = 0 if light else 3

    mark = [False] * len(zh)
    for h_word in hl:
        k = zh.find(h_word)
        if k >= 0:
            for j in range(k, k + len(h_word)):
                mark[j] = True

    y = 0
    pos = 0
    for line in _wrap(zh, f, 910, d):
        x = (W - d.textlength(line, font=f)) / 2
        for ch in line:
            col = hc if (pos < len(mark) and mark[pos]) else main
            d.text((x, y), ch, font=f, fill=col, stroke_width=st, stroke_fill=(18, 10, 6, 210))
            x += d.textlength(ch, font=f)
            pos += 1
        y += 74

    if en:
        fe = font(IT, 33)
        ec = (68, 48, 34) if light else (238, 228, 214)
        words = en.split(' ')
        cur, ls = '', []
        for w_ in words:
            n = (cur + ' ' + w_).strip()
            if d.textlength(n, font=fe) > 920 and cur:
                ls.append(cur)
                cur = w_
            else:
                cur = n
        if cur:
            ls.append(cur)
        for line in ls[:2]:
            d.text(((W - d.textlength(line, font=fe)) / 2, y + 8), line,
                   font=fe, fill=ec, stroke_width=0 if light else 2, stroke_fill=(18, 10, 6, 160))
            y += 42

    a = lay.getchannel('A').point(lambda v: int(v * p))
    lay.putalpha(a)
    base.alpha_composite(lay, (0, int(1418 + 18 * (1 - p))))

def run_episode(g):
    SC, T, DUR, TITLE, LIGHT, CLAUSES = g['SC'], g['T'], g['DUR'], g['TITLE'], g['LIGHT'], g['CLAUSES']
    TRANS = g.get('TRANS', ['circle'] * len(SC))

    def render(t):
        t = min(max(0.0, t), DUR - 0.001)
        i = max(k for k in range(len(T)) if T[k] <= t)
        base = SC[i](t)
        lt = t - T[i]
        if i > 0 and lt < 0.38:
            prev = SC[i - 1](T[i] - 0.001)
            base = apply_transition(prev, base, lt, mode=TRANS[i])
        draw_chrome(base, TITLE, LIGHT[i])
        draw_clause_subtitle(base, CLAUSES, t, LIGHT[i])
        return base.convert('RGB')

    cmd = sys.argv[1]
    if cmd == 'thumbs':
        ts = [float(x) for x in sys.argv[2].split(',')]
        ims = [render(x).resize((270, 480), Image.LANCZOS) for x in ts]
        cols = 4 if len(ims) == 16 else 8
        rows = (len(ims) + cols - 1) // cols
        sheet = Image.new('RGB', (270 * cols, 480 * rows), (24, 16, 12))
        for k, im in enumerate(ims):
            sheet.paste(im, ((k % cols) * 270, (k // cols) * 480))
        sheet.save(sys.argv[3])
        print(f'saved thumbs {len(ims)} -> {sys.argv[3]}')
    elif cmd == 'frame':
        t_val = float(sys.argv[2])
        render(t_val).save(sys.argv[3])
        print(f'saved frame t={t_val} -> {sys.argv[3]}')
    else:
        a, b_, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
        if out == '-':
            f = sys.stdout.buffer
            for n in range(a, b_):
                f.write(render(n / FPS).tobytes())
        else:
            with open(out, 'wb') as f:
                for n in range(a, b_):
                    f.write(render(n / FPS).tobytes())
