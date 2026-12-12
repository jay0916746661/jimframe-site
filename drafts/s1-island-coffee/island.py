"""咖啡101 ep73 HARIO V60｜S1-島（分層升級版）試驗片
身分照 S1（配音逐句、字幕、紙卡主物件、主題粒子、頂欄、回彈），場景照「島」：
L1 底色／L2 淡紋理／L3 黑白場景照出血／L4 大圓＋半透明直條／L5 紙卡／L6 前景框邊（左右成對、被邊緣切）／L7 書寫體英文／L8 咖啡豆粒子
用法：python3 island.py <起格> <迄格>   → 輸出 raw rgb24 到 stdout
"""
import json, math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

W, H, FPS = 1080, 1920, 30
D = os.path.dirname(os.path.abspath(__file__))
DUR = 52.4
# ---------- 色盤（咖啡 S1）：相鄰場暖↔冷跳色 ----------
ESP = (43, 26, 18); CRM = (239, 228, 204); CAR = (200, 121, 46); IND = (27, 37, 86)
VER = (168, 40, 30); INK = (18, 18, 20); GLD = (232, 176, 75); TEA = (22, 96, 92); PA = (248, 242, 230); WH = (255, 255, 255)
# ---------- 字 ----------
SANS = ("/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc", 3)
BOLD = ("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 3)
SER = ("/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc", 3)
SCR = (D + "/fonts/GreatVibes.ttf", 0); ITA = (D + "/fonts/CormorantIt.ttf", 0)
_f = {}
def font(spec, s):
    k = (spec, s)
    if k not in _f: _f[k] = ImageFont.truetype(spec[0], s, index=spec[1])
    return _f[k]

def cl(x, a=0., b=1.): return max(a, min(b, x))
def pr(t, a, b): return cl((t - a) / (b - a)) if b > a else float(t >= a)
def eo(x): return 1 - (1 - x) ** 3
def eio(x): return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
def back(x, s=1.7): x = x - 1; return x * x * ((s + 1) * x + s) + 1
def lerp(a, b, x): return a + (b - a) * x

# ---------- 字幕（逐句，時間取原片語音辨識） ----------
SUBS = [
    (0.00, "全世界最紅的手沖濾杯，", "The world's most popular pour-over dripper,"),
    (1.48, "賣點是：不幫你控制流速。", "and its selling point: it won't control the flow for you."),
    (4.04, "日本哈里歐 1921 年創立，", "Japan's HARIO was founded in 1921,"),
    (6.68, "本來做實驗室玻璃。", "originally making laboratory glass."),
    (8.52, "早期員工拿實驗漏斗，", "Early staff took a lab funnel,"),
    (10.44, "配四折濾紙沖咖啡。", "added filter paper folded in four, and brewed coffee."),
    (12.52, "80 年代日本流行梯形濾杯，", "In the '80s, Japan loved trapezoid drippers;"),
    (15.24, "哈里歐試過錐形，賣不起來。", "HARIO tried a cone. It didn't sell."),
    (17.80, "2004 年，", "In 2004,"),
    (18.80, "團隊重新挑戰，", "the team tried again"),
    (20.12, "做出 V60。", "and made the V60."),
    (21.56, "名字很直白：", "The name says it all:"),
    (22.72, "V 字圓錐，", "a V-shaped cone,"),
    (23.80, "角度 60 度。", "at a 60-degree angle."),
    (25.12, "杯壁上的螺旋肋條，", "Spiral ribs on the wall"),
    (26.68, "一路延伸到杯口。", "run all the way to the rim."),
    (28.28, "底部只有一個大孔，", "The bottom has just one big hole,"),
    (29.72, "水幾乎不受阻擋。", "so water flows almost freely."),
    (31.52, "2010 年倫敦世界沖煮大賽之後，", "After the 2010 world brewing championship in London,"),
    (34.40, "它紅遍全世界。", "it took over the world."),
    (36.16, "專業點：", "The expert bit:"),
    (37.04, "粉吸水會膨脹、排氣，", "wet grounds swell and release gas;"),
    (39.04, "肋條讓濾紙和杯壁留出空隙。", "the ribs keep a gap between paper and wall."),
    (41.88, "大孔不卡水，", "The big hole doesn't hold water back,"),
    (43.08, "流速就交給你倒水的快慢。", "so the flow is up to how fast you pour."),
    (45.40, "同一包豆子，", "Same bag of beans,"),
    (46.40, "倒快倒慢，味道就不同。", "pour fast or slow, and it tastes different."),
    (48.36, "這是它難、也好玩的地方。", "That's what makes it hard, and fun."),
]
HL = ["不幫你控制流速", "1921", "實驗室玻璃", "四折濾紙", "賣不起來", "2004", "V60", "60", "螺旋肋條", "一個大孔", "2010", "紅遍全世界",
      "專業點", "空隙", "倒水的快慢", "味道就不同", "好玩"]

# ---------- 場（一個意思一場）＋色＋L3 場景照＋L6 前景框邊 ----------
# 欄位：起點、底色、大圓色、淺底?、L3 照片、L6 框邊種類
SC = [
    (0.00, ESP, CAR, False, "pourover", "branch"),
    (4.04, CRM, IND, True, "flask", "pillar"),
    (8.52, IND, TEA, False, "flask", "branch"),
    (12.52, CAR, ESP, True, "trapezoid", "curtain"),
    (17.80, INK, VER, False, "v60", "pillar"),
    (21.56, CRM, CAR, True, "v60", "branch"),
    (25.12, TEA, IND, False, "v60", "curtain"),
    (28.28, CRM, VER, True, "pourover", "pillar"),
    (31.52, IND, GLD, False, "london", "curtain"),
    (36.16, ESP, CAR, False, "bloom", "branch"),
    (41.88, CRM, TEA, True, "pourover", "pillar"),
    (45.40, VER, ESP, False, "beans", "branch"),
]
STARTS = [s[0] for s in SC] + [DUR]
# 轉場：每種一支片最多兩次（circle＝S1 圓形擴散；push＝X1；frame＝X3 拉遠成畫；into＝X5 推進畫裡；iris＝X6 圓洞開眼）
TR = ["iris", "push", "circle", "frame", "into", "push", "circle", "frame", "iris", "into", "circle"]
TRD = 0.42

PH = json.load(open(D + "/photos.json", encoding="utf-8"))  # key → {file, credit}
_ph = {}
def photo(key):
    if key not in _ph: _ph[key] = Image.open(D + "/ph/" + PH[key]["file"]).convert("RGB")
    return _ph[key]

# ---------- L2 紋理（程式生成，四種輪流） ----------
rng = np.random.default_rng(7)
def _tex():
    out = []
    g = rng.normal(0, 1, (H // 4, W // 4)); g = Image.fromarray(np.uint8(np.clip(128 + g * 60, 0, 255))).resize((W, H), Image.BICUBIC)
    out.append(("grain", g))
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    for y in range(0, H, 36):
        for x in range((y // 36) % 2 * 18, W, 36): d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=255)
    out.append(("dots", m))
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    for k in range(-H, W, 28): d.line((k, 0, k + H, H), fill=255, width=3)
    out.append(("lines", m))
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m); r = random.Random(3)
    for _ in range(900):
        x, y = r.randrange(W), r.randrange(H); a = r.uniform(0, math.pi); l = r.uniform(10, 40)
        d.line((x, y, x + l * math.cos(a), y + l * math.sin(a)), fill=255, width=1)
    out.append(("fiber", m))
    return out
TEX = _tex()
def texture(base, k, a, light):
    name, m = TEX[k % len(TEX)]
    col = (0, 0, 0) if light else (255, 255, 255)
    lay = Image.new("RGBA", (W, H), col + (0,)); lay.putalpha(m.point(lambda v: int(v * a)))
    base.alpha_composite(lay)

# ---------- L3 黑白場景照出血（慢推） ----------
_bw = {}
def bw(key, light):
    k = (key, light)
    if k not in _bw:
        im = ImageOps.fit(photo(key), (int(W * 1.12), int(H * 1.12)), Image.LANCZOS)
        g = ImageOps.autocontrast(im.convert("L"), cutoff=2)
        _bw[k] = g
    return _bw[k]
def bwlayer(base, key, light, p, a):
    g = bw(key, light); z = lerp(1.0, 1.08, p); w, h = int(W * 1.12 / z), int(H * 1.12 / z)
    x0 = (g.width - w) // 2; y0 = (g.height - h) // 2
    c = g.crop((x0, y0, x0 + w, y0 + h)).resize((W, H), Image.BILINEAR)
    col = (0, 0, 0) if light else (255, 255, 255)
    # 淺底：暗部壓上去；深底：亮部浮上來
    m = c.point(lambda v: int((255 - v) * a)) if light else c.point(lambda v: int(v * a))
    lay = Image.new("RGBA", (W, H), col + (0,)); lay.putalpha(m); base.alpha_composite(lay)

def solid(c): return Image.new("RGBA", (W, H), c + (255,))
def disc(base, cx, cy, r, col, a=255):
    if r <= 0: return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (a,)); base.alpha_composite(lay)
def bars(base, col, p, seed):
    r = random.Random(seed); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(3):
        x = r.randrange(120, W - 160); w = r.randrange(60, 140); h = int(H * eo(cl(p * 1.3 - k * .15)))
        d.rectangle((x, H - h, x + w, H), fill=col + (46,))
    base.alpha_composite(lay)

def place(base, im, cx, cy, sc=1., rot=0., al=1.):
    if sc <= .01 or al <= .01: return
    if abs(sc - 1) > 1e-3: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
    if abs(rot) > .05: im = im.rotate(rot, Image.BILINEAR, expand=True)
    if al < .999:
        a = im.getchannel("A").point(lambda v: int(v * al)); im = im.copy(); im.putalpha(a)
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

_t = {}
def txt(s, spec, size, fill, stroke=0, sf=(0, 0, 0)):
    k = (s, spec, size, fill, stroke, sf)
    if k not in _t:
        f = font(spec, size); b = f.getbbox(s, stroke_width=stroke)
        im = Image.new("RGBA", (b[2] - b[0] + 30, b[3] - b[1] + 30), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((15 - b[0], 15 - b[1]), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sf); _t[k] = im
    return _t[k]
def reveal(base, im, cx, cy, p):
    if p <= 0: return
    w = int(im.width * p)
    if w <= 0: return
    part = im.crop((0, 0, w, im.height))
    if p < 1:
        a = np.array(part.getchannel("A"), dtype=np.float32); fe = min(60, w); a[:, w - fe:] *= np.linspace(1, 0, fe)[None, :]
        part.putalpha(Image.fromarray(a.astype(np.uint8)))
    base.alpha_composite(part, (int(cx - im.width // 2), int(cy - im.height // 2)))

# ---------- L5 紙卡 ----------
def shadowed(c, rad=0):
    sh = Image.new("RGBA", (c.width + 120, c.height + 120), (0, 0, 0, 0)); m = Image.new("L", c.size, 120)
    sh.paste((0, 0, 0, 255), (60, 78), m); sh = sh.filter(ImageFilter.GaussianBlur(22)); sh.alpha_composite(c, (60, 60)); return sh
_pc = {}
def photo_card(key, h, wmax=860, m=20):
    k = (key, h)
    if k not in _pc:
        im = photo(key); w = int(im.width * h / im.height)
        if w > wmax: im = ImageOps.fit(im, (wmax, h), Image.LANCZOS); w = wmax
        else: im = im.resize((w, h), Image.LANCZOS)
        c = Image.new("RGBA", (w + 2 * m, h + 2 * m), PA + (255,)); c.paste(im, (m, m)); _pc[k] = shadowed(c)
    return _pc[k]
def blank_card(w, h):
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(c).rounded_rectangle((0, 0, w - 1, h - 1), 24, fill=PA + (255,)); return c

# ---------- L6 前景框邊（左右成對、被畫面邊緣切；方向依物件身分） ----------
def _branch():
    im = Image.new("RGBA", (520, 1300), (0, 0, 0, 0)); d = ImageDraw.Draw(im); r = random.Random(11)
    pts = [(-40, 1300), (60, 1000), (150, 760), (250, 520), (330, 260), (380, 40)]
    d.line(pts, fill=(58, 38, 24, 255), width=22, joint="curve")
    for i, (x, y) in enumerate(pts[1:-1]):
        for s in (-1, 1):
            lx, ly = x + s * r.randint(70, 130), y - r.randint(20, 80)
            d.line((x, y, lx, ly), fill=(58, 38, 24, 255), width=9)
            lay = Image.new("RGBA", (180, 80), (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse((0, 0, 179, 79), fill=(34, 82, 46, 255))
            ImageDraw.Draw(lay).line((10, 40, 170, 40), fill=(80, 130, 80, 255), width=3)
            lay = lay.rotate(r.randint(-40, 40) + (0 if s > 0 else 180), expand=True)
            im.alpha_composite(lay, (int(lx - lay.width / 2), int(ly - lay.height / 2)))
        for _ in range(4):
            cx, cy = x + r.randint(-26, 26), y + r.randint(-10, 40)
            d.ellipse((cx - 17, cy - 17, cx + 17, cy + 17), fill=(178, 36, 30, 255)); d.ellipse((cx - 6, cy - 9, cx + 2, cy - 2), fill=(230, 120, 100, 255))
    return im
def _pillar():
    im = Image.new("RGBA", (260, 2000), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((40, 120, 220, 2000), fill=(236, 226, 206, 255))
    for x in range(64, 210, 30): d.line((x, 140, x, 2000), fill=(200, 186, 160, 255), width=6)
    d.rectangle((10, 60, 250, 130), fill=(236, 226, 206, 255)); d.rectangle((0, 0, 260, 64), fill=(214, 200, 172, 255))
    return im
def _curtain(col=(120, 28, 24)):
    im = Image.new("RGBA", (360, 1500), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i in range(7):
        x0 = i * 50; c = tuple(int(v * (0.82 + 0.18 * (i % 2))) for v in col)
        d.polygon([(x0, 0), (x0 + 60, 0), (x0 + 60 - i * 8, 1500), (x0 - i * 8, 1500)], fill=c + (255,))
    d.rectangle((0, 0, 360, 40), fill=(200, 150, 60, 255))
    return im
FR = {"branch": _branch(), "pillar": _pillar(), "curtain": _curtain()}
def frame_edges(base, kind, lt, idle_t):
    im = FR[kind]; p = eo(pr(lt, 0, .5)); sway = math.sin(idle_t * 1.6) * 6
    for side in (-1, 1):
        sp = im if side < 0 else ImageOps.mirror(im)
        if kind == "pillar":  # 柱子從下面升上來
            x = -60 if side < 0 else W + 60; y = lerp(H + 1000, H - sp.height / 2 + 120, p)
            place(base, sp, x, y)
        elif kind == "curtain":  # 布幔從上面落下
            x = 40 if side < 0 else W - 40; y = lerp(-800, sp.height / 2 - 120, p)
            place(base, sp, x + side * -sway * .5, y)
        else:  # 枝條從兩側伸進來
            x = lerp(-300, 30, p) if side < 0 else lerp(W + 300, W - 30, p)
            place(base, sp, x, H * .42, 1, sway * side * .4)

# ---------- L8 咖啡豆粒子 ----------
_bean = Image.new("RGBA", (40, 56), (0, 0, 0, 0))
ImageDraw.Draw(_bean).ellipse((0, 0, 39, 55), fill=(92, 58, 34, 230)); ImageDraw.Draw(_bean).arc((10, 2, 30, 54), 100, 260, fill=(40, 24, 14, 255), width=4)
BEANS = [(random.Random(i).uniform(0, W), random.Random(i + 99).uniform(0, H), random.Random(i + 7).uniform(.5, 1.1), random.Random(i + 3).uniform(0, 360)) for i in range(16)]
def beans(base, t, light):
    for x, y, s, r0 in BEANS:
        yy = (y - t * 40 * s) % (H + 100) - 50; xx = x + math.sin(t * .7 + r0) * 30
        place(base, _bean, xx, yy, s * .8, r0 + t * 25 * s, .55 if light else .45)

# ---------- 示意圖 ----------
def cone(d, cx, cy, s, col, w=8, fill=None):
    pts = [(cx - 160 * s, cy - 120 * s), (cx + 160 * s, cy - 120 * s), (cx + 18 * s, cy + 140 * s), (cx - 18 * s, cy + 140 * s)]
    if fill: d.polygon(pts, fill=fill)
    d.line(pts + [pts[0]], fill=col, width=w, joint="curve")
    return pts
def diag_card(kind, p, t):
    c = blank_card(760, 760); d = ImageDraw.Draw(c); cx, cy = 380, 380
    if kind == "fold":  # 正方形濾紙對折兩次＝四折
        s = int(lerp(520, 260, eo(pr(p, .0, .5))))
        if p < .5:
            d.rectangle((cx - s // 2, cy - s // 2, cx + s // 2, cy + s // 2), outline=ESP, width=8)
            d.line((cx - s // 2, cy, cx + s // 2, cy), fill=CAR, width=5)
        else:
            q = eo(pr(p, .5, 1)); r = int(lerp(260, 300, q))
            d.pieslice((cx - r, cy - r - 120, cx + r, cy + r - 120), 45, 135, fill=(238, 228, 204), outline=ESP, width=8)
            d.text((cx, cy + 260), "四折", font=font(SANS, 70), fill=VER, anchor="mm")
    elif kind == "cone":  # 錐形（示意，不是實物照）
        cone(d, cx, cy - 20, 1.6, ESP, 10, fill=(236, 214, 170))
        d.text((cx, cy + 260), "錐形（示意）", font=font(SANS, 56), fill=ESP, anchor="mm")
    elif kind == "vee":  # V 字圓錐＋60°
        cone(d, cx, cy - 40, 1.6, ESP, 10)
        a = eo(pr(p, .3, .9)); d.arc((cx - 150, cy + 60, cx + 150, cy + 360), 240, 240 + 60 * a, fill=VER, width=12)
        if a > .9: d.text((cx, cy + 280), "60°", font=font(SANS, 110), fill=VER, anchor="mm")
    elif kind == "spiral":  # 俯視：螺旋肋條長到杯口
        d.ellipse((cx - 300, cy - 300, cx + 300, cy + 300), outline=ESP, width=10); d.ellipse((cx - 50, cy - 50, cx + 50, cy + 50), fill=ESP)
        n = int(10 * eo(pr(p, 0, .8)) * 40)
        for k in range(10):
            pts = []
            for j in range(min(40, max(0, n - k * 4))):
                rr = 60 + j * 6; a = k * 36 + j * 3.2
                pts.append((cx + rr * math.cos(math.radians(a)), cy + rr * math.sin(math.radians(a))))
            if len(pts) > 1: d.line(pts, fill=CAR, width=7)
    elif kind == "hole":  # 剖面：一個大孔，水滴往下
        cone(d, cx, cy - 80, 1.5, ESP, 10, fill=(205, 225, 235))
        d.ellipse((cx - 34, cy + 120, cx + 34, cy + 150), fill=VER)
        for k in range(4):
            yy = cy + 170 + ((t * 260 + k * 60) % 220)
            d.ellipse((cx - 14, yy - 20, cx + 14, yy + 20), fill=(90, 150, 200))
    elif kind == "bloom":  # 粉膨脹＋排氣，肋條留空隙
        cone(d, cx, cy - 40, 1.6, ESP, 10)
        sw = 1 + .15 * eo(pr(p, 0, .6)); d.ellipse((cx - 150 * sw, cy - 20 * sw, cx + 150 * sw, cy + 130 * sw), fill=(110, 70, 40))
        for k, x in enumerate((-110, 0, 110)):
            yy = cy - 60 - 140 * ((t * .9 + k * .3) % 1)
            d.line((cx + x, cy - 40, cx + x, yy), fill=(120, 140, 160), width=8); d.polygon([(cx + x - 22, yy + 10), (cx + x + 22, yy + 10), (cx + x, yy - 22)], fill=(120, 140, 160))
        if p > .5:
            for s in (-1, 1): d.line((cx + s * 255, cy - 230, cx + s * 70, cy + 180), fill=GLD, width=6)
            d.text((cx + 250, cy + 300), "空隙", font=font(SANS, 56), fill=VER, anchor="mm")
    elif kind == "gauge":  # 流速表：倒水快慢
        d.arc((cx - 290, cy - 200, cx + 290, cy + 380), 200, 340, fill=ESP, width=26)
        a = math.radians(270 + 60 * math.sin(t * 2.4))
        d.line((cx, cy + 90, cx + 250 * math.cos(a), cy + 90 + 250 * math.sin(a)), fill=VER, width=14); d.ellipse((cx - 26, cy + 64, cx + 26, cy + 116), fill=ESP)
        d.text((cx - 250, cy + 220), "慢", font=font(SANS, 70), fill=ESP, anchor="mm"); d.text((cx + 250, cy + 220), "快", font=font(SANS, 70), fill=ESP, anchor="mm")
    return shadowed(c)

def capsule(s, col, fg=WH, size=64):
    f = font(SANS, size); b = f.getbbox(s); w = b[2] - b[0] + 80; h = b[3] - b[1] + 50
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=col + (255,))
    d.text((w / 2, h / 2), s, font=f, fill=fg, anchor="mm"); return im
def stamp(base, cx, cy, s, p, col=VER, size=96, rot=-7):
    if p <= 0: return
    place(base, capsule(s, col, size=size), cx, cy, lerp(2.3, 1, eo(p)), rot, min(1, p * 3))
def counter(base, a, b, p, cx, cy, col, size=210):
    v = int(round(lerp(a, b, eo(p)))); place(base, txt(str(v), SER, size, col), cx, cy)
def hand_circle(base, cx, cy, rx, ry, p, col=VER):
    if p <= 0: return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(lay).arc((cx - rx, cy - ry, cx + rx, cy + ry), -100, -100 + 380 * p, fill=col + (255,), width=10)
    base.alpha_composite(lay)

# ---------- 每場的 L5／L7 內容 ----------
def credit(base, key, light):
    if not key: return
    col = (40, 30, 22, 220) if light else (255, 255, 255, 210)
    ImageDraw.Draw(base).text((56, 176), "照片：" + PH[key]["credit"], font=font(BOLD, 24), fill=col)

def content(i, b, lt, dur, light, t):
    ink = ESP if light else CRM; cy = 760
    key = None
    if i == 0:
        key = "v60"; y = lerp(-600, cy, back(pr(lt, 0, .55)))
        place(b, photo_card("v60", 760), W / 2, y, 1, -3 + math.sin(t * 1.3) * 1.2)
        stamp(b, W / 2, cy + 470, "不幫你控制流速", pr(lt, 1.55, 1.85), VER, 78)
        reveal(b, txt("the famous cone", SCR, 110, GLD), W / 2, 420, eio(pr(lt, .6, 1.6)))
    elif i == 1:
        key = "flask"; x = lerp(W + 600, W / 2 + 90, back(pr(lt, 0, .5)))
        place(b, photo_card("flask", 640, 620), x, cy + 60, 1, 4)
        counter(b, 1900, 1921, pr(lt, .3, 1.4), 300, 420, VER)
        place(b, capsule("實驗室玻璃", IND, size=56), 300, 600, 1, -4, eo(pr(lt, 2.6, 3.0)))
        reveal(b, txt("since 1921", SCR, 96, IND), 720, 390, eio(pr(lt, 1.4, 2.4)))
    elif i == 2:
        key = "funnel"; x = lerp(-600, 330, back(pr(lt, 0, .5)))
        place(b, photo_card("funnel", 600, 520), x, cy - 40, 1, -5)
        place(b, diag_card("fold", pr(lt, 1.9, 3.6), t), lerp(W + 500, 760, back(pr(lt, 1.8, 2.3))), cy + 260, .62, 6)
        reveal(b, txt("lab funnel", SCR, 100, GLD), W / 2, 390, eio(pr(lt, .6, 1.5)))
    elif i == 3:
        key = "trapezoid"
        place(b, photo_card("trapezoid", 560, 480), lerp(-500, 300, back(pr(lt, 0, .5))), cy, 1, -4)
        place(b, diag_card("cone", 0, t), lerp(W + 500, 780, back(pr(lt, 2.6, 3.1))), cy + 140, .62, 5)
        place(b, capsule("梯形 流行", ESP, size=52), 300, cy - 380, 1, -4, eo(pr(lt, .6, 1.0)))
        stamp(b, 780, cy + 520, "賣不起來", pr(lt, 4.0, 4.3), VER, 80)
        reveal(b, txt("not yet", SCR, 110, INK), 760, 420, eio(pr(lt, 3.2, 4.0)))
    elif i == 4:
        key = "v60"
        counter(b, 1980, 2004, pr(lt, 0, 1.0), W / 2, 540, GLD, 230)
        y = lerp(H + 700, cy + 160, back(pr(lt, 2.2, 2.75)))
        place(b, photo_card("v60", 640), W / 2, y, 1, 3 + math.sin(t) * 1.2)
        place(b, capsule("V60", VER, size=90), W / 2 + 300, cy + 470, 1, -8, eo(pr(lt, 2.8, 3.2)))
        reveal(b, txt("try again", SCR, 100, CRM), W / 2, 350, eio(pr(lt, 1.0, 2.0)))
    elif i == 5:
        place(b, diag_card("vee", pr(lt, 1.0, 3.0), t), W / 2, lerp(-600, cy, back(pr(lt, 0, .55))), 1, -2)
        place(b, capsule("V 字圓錐", ESP, size=56), 290, cy - 470, 1, -5, eo(pr(lt, 1.2, 1.5)))
        reveal(b, txt("Vee · Sixty", SCR, 110, VER), W / 2, 370, eio(pr(lt, 2.2, 3.2)))
    elif i == 6:
        place(b, diag_card("spiral", pr(lt, .4, 2.6), t), lerp(W + 700, W / 2, back(pr(lt, 0, .5))), cy, 1, 3)
        place(b, capsule("螺旋肋條", CAR, size=60), W / 2, cy + 470, 1, -3, eo(pr(lt, .8, 1.2)))
        reveal(b, txt("spiral ribs", SCR, 110, GLD), W / 2, 370, eio(pr(lt, 1.6, 2.6)))
    elif i == 7:
        key = "pourover"
        place(b, photo_card("pourover", 520, 420), lerp(-500, 280, back(pr(lt, 1.3, 1.8))), cy + 380, .9, -6)
        place(b, diag_card("hole", pr(lt, 0, 1), t), lerp(-700, 640, back(pr(lt, 0, .5))), cy - 60, .85, 3)
        hand_circle(b, 640, cy + 50, 120, 70, pr(lt, .6, 1.2))
        reveal(b, txt("one big hole", SCR, 96, VER), W / 2, 360, eio(pr(lt, 1.4, 2.4)))
    elif i == 8:
        key = "london"; place(b, photo_card("london", 600, 760), W / 2, lerp(-600, cy + 40, back(pr(lt, 0, .55))), 1, -3)
        counter(b, 2000, 2010, pr(lt, .3, 1.3), W / 2, 330, WH, 200)
        place(b, capsule("紅遍全世界", VER, size=60), W / 2, cy + 500, 1, 4, eo(pr(lt, 2.9, 3.3)))
        reveal(b, txt("London, 2010", SCR, 90, CRM), W / 2, 470, eio(pr(lt, 1.3, 2.3)))
    elif i == 9:
        key = "bloom"; place(b, txt("專業點", SANS, 120, GLD, 4, INK), W / 2, 300, lerp(1.8, 1, eo(pr(lt, 0, .4))), 0, eo(pr(lt, 0, .3)))
        place(b, photo_card("bloom", 470, 420), lerp(-500, 290, back(pr(lt, .5, 1.0))), cy + 30, 1, -5)
        place(b, diag_card("bloom", pr(lt, 2.9, 5.2), t), lerp(W + 600, 760, back(pr(lt, 2.7, 3.2))), cy + 240, .62, 5)
        reveal(b, txt("bloom", SCR, 100, CRM), 300, 470, eio(pr(lt, 1.2, 2.0)))
    elif i == 10:
        key = "pour"; place(b, photo_card("pour", 600, 560), lerp(W + 600, 330, back(pr(lt, 0, .5))), cy, 1, 4)
        place(b, diag_card("gauge", pr(lt, 1.2, 2), t), lerp(W + 600, 770, back(pr(lt, 1.2, 1.7))), cy + 300, .55, -4)
        place(b, capsule("交給你", VER, size=60), 760, cy - 420, 1, -6, eo(pr(lt, 1.8, 2.2)))
        reveal(b, txt("your pour", SCR, 100, TEA), 360, 390, eio(pr(lt, 1.0, 2.0)))
    elif i == 11:
        key = "beans"; place(b, photo_card("beans", 520, 520), W / 2, lerp(-500, 640, back(pr(lt, 0, .5))), 1, -3 + math.sin(t * 1.2))
        sl = eo(pr(lt, 1.2, 1.6)); fa = eo(pr(lt, 1.5, 1.9))
        place(b, capsule("倒慢", IND, size=64), lerp(-200, 290, sl), 1110, 1, -5 + math.sin(t * 2) * 3)
        place(b, capsule("倒快", ESP, size=64), lerp(W + 200, 790, fa), 1110, 1, 5 - math.sin(t * 2) * 3)
        place(b, txt("VS", SANS, 90, GLD, 4, INK), W / 2, 1110, 1, 0, eo(pr(lt, 1.9, 2.2)))
        place(b, capsule("你是一刀流，還是分段注水？", GLD, INK, 48), W / 2, 1270, 1, 0, eo(pr(lt, 4.3, 4.7)))
        reveal(b, txt("hard, and fun", SCR, 100, GLD), W / 2, 360, eio(pr(lt, 3.0, 4.0)))
    return key

def scene(i, t):
    st, bg, cc, light, l3, fr = SC[i]; lt = t - st; dur = STARTS[i + 1] - st; p = pr(lt, 0, dur)
    b = solid(bg)
    texture(b, i + (1 if lt > dur * .5 else 0), .10 if light else .14, light)              # L2（場中換一次紋理）
    bwlayer(b, l3, light, p, lerp(0, .30 if light else .34, eo(pr(lt, .1, .9))))           # L3 推入
    side = (-1, 1, 0)[i % 3]                                                                # 構圖軸輪流
    disc(b, W // 2 + side * 180, 800, int(lerp(0, 470, eo(pr(lt, 0, .6)))), cc, 235)        # L4 大圓
    bars(b, (255, 255, 255) if not light else (0, 0, 0), p, i)                             # L4 直條
    beans_bg = beans(b, t, light)                                                           # L8（在主體後也在前，先畫一層）
    key = content(i, b, lt, dur, light, t)                                                  # L5＋L7
    frame_edges(b, fr, lt, t)                                                               # L6 前景框邊
    return b, light, key

def chrome(b, light):
    col = (30, 22, 16, 230) if light else (255, 255, 255, 220); d = ImageDraw.Draw(b); f = font(BOLD, 30)
    d.text((56, 104), "● HARIO V60｜為什麼賣點是不控制", font=f, fill=col)
    d.text((W - 56 - d.textlength("咖啡101", font=f), 104), "咖啡101", font=f, fill=col)
    d.line((56, 152, W - 56, 152), fill=col[:3] + (90,), width=2)

def wrap(s, f, mw, d):
    parts, cur = [], ""
    for ch in s:
        if d.textlength(cur + ch, font=f) > mw and cur and ch not in "，。：、？！":
            parts.append(cur); cur = ch
        else: cur += ch
    if cur: parts.append(cur)
    if len(parts) > 1 and len(parts[-1]) <= 2: parts[-2] += parts[-1]; parts.pop()
    return parts
_sub = {}
def subtitle(b, t):
    k = max(j for j in range(len(SUBS)) if SUBS[j][0] <= t + .02)
    if k not in _sub:
        zh, en = SUBS[k][1], SUBS[k][2]; f = font(SANS, 58); fe = font(ITA, 38)
        lay = Image.new("RGBA", (W, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        zl = wrap(zh, f, 900, d); words = en.split(); el, cur = [], ""
        for w_ in words:
            n = (cur + " " + w_).strip()
            if d.textlength(n, font=fe) > 900 and cur: el.append(cur); cur = w_
            else: cur = n
        el.append(cur)
        hgt = len(zl) * 78 + len(el) * 46 + 40; y0 = 0
        d.rounded_rectangle((60, y0, W - 60, y0 + hgt), 30, fill=(16, 12, 10, 175))
        mark = [False] * len(zh)
        for h in HL:
            q = zh.find(h)
            if q >= 0:
                for j in range(q, q + len(h)): mark[j] = True
        y = y0 + 18; pos = 0
        for L in zl:
            x = (W - d.textlength(L, font=f)) / 2
            for ch in L:
                d.text((x, y), ch, font=f, fill=GLD if mark[pos] else WH); x += d.textlength(ch, font=f); pos += 1
            y += 78
        for L in el: d.text(((W - d.textlength(L, font=fe)) / 2, y + 4), L, font=fe, fill=(232, 222, 206)); y += 46
        _sub[k] = (lay, SUBS[k][0])
    lay, s0 = _sub[k]; p = eo(pr(t, s0, s0 + .25))
    if p < 1: lay = lay.copy(); lay.putalpha(lay.getchannel("A").point(lambda v: int(v * p)))
    b.alpha_composite(lay, (0, int(1440 + 20 * (1 - p))))

# ---------- 轉場 ----------
def trans(kind, a, bb, q):
    if kind == "circle":
        m = Image.new("L", (W, H), 0); r = int(lerp(0, 1150, eio(q))); ImageDraw.Draw(m).ellipse((W / 2 - r, 800 - r, W / 2 + r, 800 + r), fill=255)
        out = a.copy(); out.paste(bb, (0, 0), m); return out
    if kind == "push":  # X1 整片推入
        x = int(W * eio(q)); out = Image.new("RGBA", (W, H)); out.paste(a, (-x, 0)); out.paste(bb, (W - x, 0)); return out
    if kind == "frame":  # X3 拉遠成畫：舊場縮成牆上一幅畫（金框），新場在後
        s = lerp(1, .36, eio(q)); out = bb.copy(); fr = a.resize((int(W * s), int(H * s)), Image.BILINEAR)
        fw = Image.new("RGBA", (fr.width + 36, fr.height + 36), GLD + (255,)); fw.paste(fr, (18, 18))
        place(out, shadowed(fw), W / 2, 800, 1, 0, 1 - pr(q, .75, 1)); return out
    if kind == "into":  # X5 推進畫裡：舊場放大淡出到新場
        s = lerp(1, 2.6, eio(q)); out = bb.copy(); big = a.resize((int(W * s), int(H * s)), Image.BILINEAR)
        place(out, big, W / 2, 800 * s - (800 * s - 800), 1, 0, 1 - eio(q)); return out
    if kind == "iris":  # X6 圓洞開眼：先收成小圓，再從圓洞打開新場
        if q < .5:
            m = Image.new("L", (W, H), 0); r = int(lerp(1150, 0, eio(q * 2))); ImageDraw.Draw(m).ellipse((W / 2 - r, 800 - r, W / 2 + r, 800 + r), fill=255)
            out = solid(INK); out.paste(a, (0, 0), m); return out
        m = Image.new("L", (W, H), 0); r = int(lerp(0, 1150, eio((q - .5) * 2))); ImageDraw.Draw(m).ellipse((W / 2 - r, 800 - r, W / 2 + r, 800 + r), fill=255)
        out = solid(INK); out.paste(bb, (0, 0), m); return out
    return bb

def frame_at(t):
    i = max(j for j in range(len(SC)) if SC[j][0] <= t)
    b, light, key = scene(i, t)
    if i > 0 and t - SC[i][0] < TRD:
        a, _, _ = scene(i - 1, t)
        b = trans(TR[i - 1], a, b, (t - SC[i][0]) / TRD)
    credit(b, key, light); chrome(b, light); subtitle(b, t)
    return b.convert("RGB")

if __name__ == "__main__":
    a, z = int(sys.argv[1]), int(sys.argv[2])
    if len(sys.argv) > 3 and sys.argv[3] == "png":
        for f in range(a, z): frame_at(f / FPS).save(f"{D}/chk/{f:05d}.png")
    else:
        out = sys.stdout.buffer
        for f in range(a, z): out.write(frame_at(f / FPS).tobytes())
