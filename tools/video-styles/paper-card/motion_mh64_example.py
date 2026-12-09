# 範例：藝術101 mh64 的 S1 紙卡故事動畫。路徑（/home/claude/...、Veo 影格資料夾）是當時工作環境的，換集時改成新集數的圖、JSON、T 陣列與 Veo 影格。
"""藝術101 動態模板試做：mh64 梵谷《雨中的橋》
平塗色底＋紙卡主物件＋書寫標題＋每 1–1.5 秒一個動作＋運鏡轉場。
用法: python3 motion.py <start_frame> <end_frame> <out.raw>
"""
import json, math, random, sys
import cv2; cv2.setNumThreads(0)
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps

W, H, FPS = 1080, 1920, 30
ROOT = '/home/claude/site/tools/reel-render/episodes/art101/'
EP = json.load(open(ROOT + 'art101_mh64.json'))
LINES = EP['lines']
# 每句起點（從舊版字幕變化偵測，秒）
T = [0.0, 4.8, 11.0, 15.9, 20.0, 23.7, 29.7, 35.1, 38.7, 43.8, 49.27]
DUR = 49.27

# ---------- 色票 ----------
INDIGO = (27, 37, 86); VERM = (168, 40, 30); CREAM = (239, 228, 204)
INK = (18, 18, 20); GREEN = (31, 59, 45); GOLD = (214, 172, 104); WHITE = (255, 255, 255)

F_SANS = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
F_SERIF = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc'
F_SCRIPT = '/home/claude/w/great-vibes-latin-400-normal.ttf'
F_CORM = '/home/claude/w/cormorant-garamond-latin-600-italic.ttf'
_fc = {}
def font(p, s):
    k = (p, s)
    if k not in _fc:
        idx = 0
        if p.endswith('.ttc'):
            idx = 3  # TC
        try:
            _fc[k] = ImageFont.truetype(p, s, index=idx)
        except Exception:
            _fc[k] = ImageFont.truetype(p, s)
    return _fc[k]

# ---------- 緩動 ----------
def cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def prog(t, a, b): return cl((t - a) / (b - a)) if b > a else float(t >= a)
def eo(x): return 1 - (1 - x) ** 3
def eio(x): return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
def back(x, s=1.7):
    x = x - 1
    return x * x * ((s + 1) * x + s) + 1
def lerp(a, b, x): return a + (b - a) * x

# ---------- 素材 ----------
HIRO = Image.open(ROOT + 'img/art101_mh64_hiro.jpg').convert('RGB')
VG = Image.open(ROOT + 'img/art101_mh64_vg.jpg').convert('RGB')
VG_INNER_BOX = (300, 220, 1600, 2375)   # 梵谷畫心（不含邊框）
VG_INNER = VG.crop(VG_INNER_BOX)
import glob as _g
VEO_G = sorted(_g.glob('/home/claude/veo/g/*.jpg'))

def pad(img, m, col):
    o = Image.new('RGB', (img.width + 2 * m, img.height + 2 * m), col)
    o.paste(img, (m, m)); return o
PAD = 900
HIRO_P = pad(HIRO, PAD, INK)
VG_P = pad(VG, PAD, INK)

def camera(src_p, cx, cy, s):
    """src 座標系 (cx,cy) 置中，s=每原圖像素放大倍率"""
    hw, hh = W / 2 / s, H / 2 / s
    box = (cx - hw + PAD, cy - hh + PAD, cx + hw + PAD, cy + hh + PAD)
    return src_p.resize((W, H), Image.BILINEAR, box=box)

_card = {}
def card(key, img, h, margin=16, paper=(244, 236, 218)):
    k = (key, h)
    if k not in _card:
        w = int(img.width * h / img.height)
        im = img.resize((w, h), Image.LANCZOS)
        c = Image.new('RGBA', (w + 2 * margin, h + 2 * margin), paper + (255,))
        c.paste(im, (margin, margin))
        # 陰影
        sh = Image.new('RGBA', (c.width + 80, c.height + 80), (0, 0, 0, 0))
        m = Image.new('L', (c.width, c.height), 150)
        sh.paste((0, 0, 0, 255), (40, 52), m)
        sh = sh.filter(ImageFilter.GaussianBlur(22))
        sh.alpha_composite(c, (40, 40))
        _card[k] = sh
    return _card[k]

def place(base, layer, cx, cy, scale=1.0, rot=0.0, alpha=1.0):
    if scale <= 0.01 or alpha <= 0.01: return
    im = layer
    if abs(scale - 1) > 1e-3:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BILINEAR)
    if abs(rot) > 0.05:
        im = im.rotate(rot, Image.BILINEAR, expand=True)
    if alpha < 0.999:
        a = im.getchannel('A').point(lambda v: int(v * alpha))
        im = im.copy(); im.putalpha(a)
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

def text_layer(txt, f, fill, stroke=0, sfill=(0, 0, 0)):
    b = f.getbbox(txt, stroke_width=stroke)
    im = Image.new('RGBA', (b[2] - b[0] + 20, b[3] - b[1] + 20), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10 - b[0], 10 - b[1]), txt, font=f, fill=fill, stroke_width=stroke, stroke_fill=sfill)
    return im

_tl = {}
def tl(txt, path, size, fill, stroke=0, sfill=(0, 0, 0)):
    k = (txt, path, size, fill, stroke, sfill)
    if k not in _tl: _tl[k] = text_layer(txt, font(path, size), fill, stroke, sfill)
    return _tl[k]

def reveal(base, layer, x, y, p, anchor='c'):
    """由左到右書寫揭露"""
    if p <= 0: return
    w = int(layer.width * p)
    if w <= 0: return
    part = layer.crop((0, 0, w, layer.height))
    # 邊緣羽化
    if p < 1:
        a = np.array(part.getchannel('A'), dtype=np.float32)
        fe = min(60, w)
        a[:, w - fe:] *= np.linspace(1, 0, fe)[None, :]
        part.putalpha(Image.fromarray(a.astype(np.uint8)))
    ox = x - layer.width // 2 if anchor == 'c' else x
    base.alpha_composite(part, (int(ox), int(y - layer.height // 2)))

def solid(col): return Image.new('RGBA', (W, H), col + (255,))

def disc(base, cx, cy, r, col, a=255):
    if r <= 0: return
    d = ImageDraw.Draw(base)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (a,))

def overlay_disc(base, cx, cy, r, col, a):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (a,))
    base.alpha_composite(lay)

# ---------- 雨 ----------
rng = random.Random(7)
DROPS = [(rng.uniform(-300, W + 300), rng.uniform(0, H), rng.uniform(1400, 2300), rng.uniform(40, 110), rng.uniform(.25, 1)) for _ in range(170)]
def rain(base, t, strength=1.0):
    if strength <= 0: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ang = 0.18  # 斜雨
    for x0, y0, sp, ln, a in DROPS:
        y = (y0 + sp * t) % (H + 200) - 100
        x = x0 + (y - y0) * ang * 0  # 固定欄位，靠角度畫斜線
        x = (x0 - sp * t * ang) % (W + 600) - 300
        d.line((x, y, x + ln * ang, y + ln), fill=(225, 232, 245, int(70 * a * strength)), width=2)
    base.alpha_composite(lay)

# ---------- 共用 UI ----------
TAG = EP['tag']
def chrome(base, t, light_bg):
    col = (40, 34, 28, 210) if light_bg else (240, 230, 210, 200)
    d = ImageDraw.Draw(base)
    d.text((56, 104), '● ' + TAG, font=font(F_SANS, 28), fill=col)
    f = font(F_SANS, 28)
    d.text((W - 56 - d.textlength('藝術101', font=f), 104), '藝術101', font=f, fill=col)
    d.line((56, 150, W - 56, 150), fill=col[:3] + (90,), width=2)

def wrap(txt, f, maxw, d):
    out, cur = [], ''
    for ch in txt:
        if d.textlength(cur + ch, font=f) > maxw and cur:
            out.append(cur); cur = ch
        else:
            cur += ch
    if cur: out.append(cur)
    # 避免標點開頭
    for i in range(1, len(out)):
        if out[i][0] in '，。、？！）》':
            out[i - 1] += out[i][0]; out[i] = out[i][1:]
    return [o for o in out if o]

def subtitle(base, i, t, light_bg):
    ln = LINES[i]
    lt = t - T[i]
    p = eo(prog(lt, 0, .35))
    if p <= 0: return
    zh, en, hl = ln['zh'], ln['en'], ln.get('hl', [])
    f = font(F_SANS, 54)
    lay = Image.new('RGBA', (W, 420), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    lines = wrap(zh, f, 900, d)
    y = 0
    main = INK if light_bg else WHITE
    hcol = VERM if light_bg else GOLD
    stroke = 0 if light_bg else 3
    # 標出高亮字位置
    mark = [False] * len(zh)
    for h in hl:
        k = zh.find(h)
        if k >= 0:
            for j in range(k, k + len(h)): mark[j] = True
    pos = 0
    for L in lines:
        x = (W - d.textlength(L, font=f)) / 2
        for ch in L:
            while pos < len(zh) and zh[pos] != ch: pos += 1
            c = hcol if pos < len(zh) and mark[pos] else main
            d.text((x, y), ch, font=f, fill=c, stroke_width=stroke, stroke_fill=(0, 0, 0, 200))
            x += d.textlength(ch, font=f); pos += 1
        y += 74
    fe = font(F_CORM, 34)
    ecol = (60, 50, 40) if light_bg else (225, 220, 210)
    for L in wrap(en.replace(' ', ' '), fe, 920, d) if False else wrap_en(en, fe, 920, d):
        d.text(((W - d.textlength(L, font=fe)) / 2, y + 8), L, font=fe, fill=ecol, stroke_width=0 if light_bg else 2, stroke_fill=(0, 0, 0, 160))
        y += 42
    a = lay.getchannel('A').point(lambda v: int(v * p)); lay.putalpha(a)
    base.alpha_composite(lay, (0, int(1405 + 24 * (1 - p))))

def wrap_en(txt, f, maxw, d):
    out, cur = [], ''
    for w_ in txt.split(' '):
        nxt = (cur + ' ' + w_).strip()
        if d.textlength(nxt, font=f) > maxw and cur:
            out.append(cur); cur = w_
        else:
            cur = nxt
    if cur: out.append(cur)
    return out

def shade_bottom(base, a=170):
    g = np.linspace(0, 1, 760) ** 1.6
    al = (g * a).astype(np.uint8)
    lay = Image.new('RGBA', (W, 760), (0, 0, 0, 0))
    lay.putalpha(Image.fromarray(np.repeat(al[:, None], W, 1)))
    lay2 = Image.new('RGBA', (W, 760), (8, 8, 12, 255)); lay2.putalpha(lay.getchannel('A'))
    base.alpha_composite(lay2, (0, H - 760))

def credit(base, txt, light):
    ImageDraw.Draw(base).text((56, 162), txt, font=font(F_SANS, 22), fill=(70, 60, 50, 200) if light else (220, 210, 190, 170))

def stamp(base, cx, cy, txt, p, col=VERM, size=150):
    if p <= 0: return
    s = lerp(2.3, 1.0, eo(p))
    box = Image.new('RGBA', (size + 40, size + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(box)
    d.rounded_rectangle((20, 20, size + 20, size + 20), 14, fill=col + (235,))
    f = font(F_SERIF, int(size * .36))
    # 直書兩字
    chars = list(txt)
    if len(chars) == 2:
        for k, ch in enumerate(chars):
            d.text((20 + size / 2, 20 + size * (.3 + .4 * k)), ch, font=f, fill=CREAM, anchor='mm')
    else:
        d.text((20 + size / 2, 20 + size / 2), txt, font=f, fill=CREAM, anchor='mm')
    place(base, box, cx, cy, s, -8, min(1, p * 3))

# 統一卡片
def hiro_card(h): return card('hiro', HIRO, h)
def vg_card(h): return card('vg', VG, h)

# ---------- 分場 ----------
def hiro_cam(t):
    """S2–S3 連續運鏡（廣重原圖）"""
    # S2: 0→4.9 由天空往下搖；S3: 推進到橋上行人
    a = (459, 560, 1.36); b = (459, 770, 1.47); c = (440, 925, 2.05); d_ = (430, 950, 2.25)
    if t < T[3]:
        x = eio(prog(t, T[2], T[3]))
        return tuple(lerp(a[k], b[k], x) for k in range(3))
    lt = t - T[3]
    if lt < 1.1:
        x = eio(lt / 1.1)
        return tuple(lerp(b[k], c[k], x) for k in range(3))
    x = prog(lt, 1.1, T[4] - T[3])
    return tuple(lerp(c[k], d_[k], x) for k in range(3))

def vg_cam(t):
    """S7–S8 連續運鏡（梵谷原圖）"""
    inner_c = ((VG_INNER_BOX[0] + VG_INNER_BOX[2]) / 2, (VG_INNER_BOX[1] + VG_INNER_BOX[3]) / 2)
    a = (inner_c[0], inner_c[1], 1.5); b = (960, 1296, 0.76)
    c = (175, 760, 1.55); d_ = (175, 1950, 1.55)
    if t < T[8]:
        lt = t - T[7]
        x = eio(prog(lt, 0.15, 1.6))
        return tuple(lerp(a[k], b[k], x) for k in range(3))
    lt = t - T[8]
    if lt < .8:
        x = eio(lt / .8)
        return tuple(lerp(b[k], c[k], x) for k in range(3))
    x = eio(prog(lt, .8, T[9] - T[8]))
    return tuple(lerp(c[k], d_[k], x) for k in range(3))

# 600 張的卡片堆
def _mk_pile():
    r = random.Random(11)
    cards = []
    srcs = []
    for k in range(14):
        img = HIRO if k % 3 else VG_INNER
        w0 = r.randint(220, 420); h0 = int(w0 * 1.5)
        x0 = r.randint(0, max(1, img.width - w0)); y0 = r.randint(0, max(1, img.height - h0))
        cr = img.crop((x0, y0, x0 + w0, min(img.height, y0 + h0)))
        # 色相變化＝不同版畫
        hsv = np.array(cr.convert('HSV')).astype(np.int16)
        hsv[..., 0] = (hsv[..., 0] + r.randint(-40, 40)) % 256
        cr = Image.fromarray(hsv.astype(np.uint8), 'HSV').convert('RGB')
        srcs.append(card('pile%d' % k, cr, 330, margin=12))
    for k in range(38):
        side = r.choice(['l', 'r', 't', 'b'])
        sx = {'l': -400, 'r': W + 400}.get(side, r.uniform(0, W))
        sy = {'t': -400, 'b': H + 400}.get(side, r.uniform(200, 1400))
        ex, ey = r.gauss(W / 2, 160), min(1120, max(800, r.gauss(960, 110)))
        cards.append(dict(src=srcs[k % len(srcs)], sx=sx, sy=sy, ex=ex, ey=ey,
                          r0=r.uniform(-90, 90), r1=r.uniform(-25, 25), t0=0.35 + k * 0.085))
    return cards
PILE = None

def frame(fi, ui=True):
    global PILE
    t = fi / FPS
    i = max(k for k in range(10) if T[k] <= t)
    lt = t - T[i]
    light = False
    base = None

    if i == 0:
        base = solid(INDIGO)
        r = lerp(0, 430, eo(prog(lt, 0.1, 1.1)))
        disc(base, W / 2, 860, r, (40, 54, 120))
        place(base, tl('1887 · after Hiroshige', F_CORM, 44, GOLD), W / 2, 225, alpha=prog(lt, .1, .5))
        reveal(base, tl('Van Gogh', F_SCRIPT, 170, GOLD), W / 2, 330, eo(prog(lt, .15, 1.2)))
        y = lerp(-900, 900, back(prog(lt, 0, .75), 1.2))
        sc = lerp(1.0, 1.045, prog(lt, .75, 4.8))
        place(base, vg_card(860), W / 2, y, sc, lerp(-9, -2.5, eo(prog(lt, 0, .9))))
        stamp(base, W / 2 + 290, 1200, '臨摹', prog(lt, 2.3, 2.55))
        rain(base, t, .6)
    elif i == 1:
        base = solid(CREAM); light = True
        disc(base, W / 2, 900, lerp(0, 360, back(prog(lt, .1, .8))), VERM)
        n = int(lerp(1800, 1857, eo(prog(lt, .0, 1.3))))
        place(base, tl(str(n), F_SERIF, 230, INK), W / 2, 380, alpha=prog(lt, 0, .25))
        reveal(base, tl('Hiroshige', F_SCRIPT, 130, (120, 30, 22)), W / 2, 560, eo(prog(lt, .9, 2.0)))
        y = lerp(H + 700, 1030, back(prog(lt, 1.9, 2.7), 1.1))
        place(base, hiro_card(620), W / 2, y, lerp(1, 1.06, prog(lt, 2.7, 6.2)), lerp(10, 3, eo(prog(lt, 1.9, 2.9))))
        lab = tl('名所江戶百景．大橋驟雨', F_SERIF, 40, INK)
        place(base, lab, W / 2, 1385 - 30 * (1 - eo(prog(lt, 2.9, 3.4))), alpha=prog(lt, 2.9, 3.4))
        credit(base, '圖：歌川廣重《大橋驟雨》1857；Wikimedia Commons（公有領域）', True) if lt > 2 else None
    elif i in (2, 3):
        cx, cy, s = hiro_cam(t)
        if i == 2:
            k = min(155, max(1, int(lt * 30) + 1))
            base = Image.open('/home/claude/veo/f/%04d.jpg' % k).convert('RGBA')
        else:
            base = camera(HIRO_P, cx, cy, s).convert('RGBA')
        if i == 2:
            rain(base, t, 0.4)
            fl = prog(lt, 2.0, 2.06) - prog(lt, 2.12, 2.35)
            if fl > 0: base.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(150 * fl))))
            for k, ch in enumerate('驟雨'):
                p = prog(lt, .5 + k * .25, .8 + k * .25)
                place(base, tl(ch, F_SERIF, 190, CREAM, 4, (20, 20, 30)), W - 150, 470 + k * 215, lerp(1.4, 1, eo(p)), alpha=p)
            place(base, tl('SUDDEN SHOWER', F_CORM, 40, CREAM, 2, (20, 20, 30)), W - 150, 260, alpha=prog(lt, .4, .9))
        else:
            rain(base, t, 1.0)
            # 手繪圈出行人
            p = eo(prog(lt, 1.1, 1.8))
            if p > 0:
                lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
                ImageDraw.Draw(lay).arc((170, 700, 910, 1270), -200, -200 + 360 * p, fill=GOLD + (255,), width=9)
                base.alpha_composite(lay)
            # 木筏特寫卡
            raft = HIRO.crop((40, 700, 470, 820))
            rc = card('raft', raft, 150, 10)
            p2 = prog(lt, 2.0, 2.45)
            place(base, rc, W / 2 + 40, 330, lerp(.2, 1, back(p2)), lerp(-14, -4, eo(p2)), alpha=min(1, p2 * 3))
            if p2 > .5:
                place(base, tl('撐木筏的人', F_SERIF, 40, CREAM, 3, (20, 20, 30)), W / 2 + 40, 480, alpha=prog(lt, 2.3, 2.6))
        shade_bottom(base)
        if i == 2:
            credit(base, 'AI 動畫示意（Gemini Veo）｜原作：歌川廣重《大橋驟雨》1857', False)
        else:
            credit(base, '原作：歌川廣重《名所江戶百景．大橋驟雨》1857；Wikimedia Commons（公有領域）', False)
    elif i == 4:
        base = solid(INK)
        p = prog(lt, .3, 1.6)
        hc = hiro_card(600)
        g = ImageOps.grayscale(hc.convert('RGB')).convert('RGBA'); g.putalpha(hc.getchannel('A'))
        mix = Image.blend(hc, g, eo(p))
        place(base, mix, W / 2, lerp(980, 1060, prog(lt, 0, 3.7)), lerp(1, .9, prog(lt, 0, 3.7)), lerp(0, 4, prog(lt, 0, 3.7)), alpha=lerp(1, .55, prog(lt, 1.0, 3.5)))
        ps = prog(lt, .15, .45)
        place(base, tl('1858', F_SERIF, 250, CREAM), W / 2, 370, lerp(1.7, 1, eo(ps)), alpha=ps)
        place(base, tl('廣重 逝世', F_SERIF, 46, (190, 180, 165)), W / 2, 545, alpha=prog(lt, .8, 1.3))
        rain(base, t, .5)
    elif i == 5:
        if PILE is None: PILE = _mk_pile()
        base = solid(VERM)
        disc(base, W / 2, 960, lerp(0, 470, eo(prog(lt, 0, 1))), (128, 26, 20))
        for c in PILE:
            p = prog(lt, c['t0'], c['t0'] + .55)
            if p <= 0: continue
            e = eo(p)
            place(base, c['src'], lerp(c['sx'], c['ex'], e), lerp(c['sy'], c['ey'], e), .72, lerp(c['r0'], c['r1'], e))
        n = int(lerp(0, 600, eo(prog(lt, .3, 3.8))))
        place(base, tl(f'{n}+', F_SERIF, 210, CREAM, 0), W / 2, 300, lerp(1.25, 1, eo(prog(lt, 0, .4))), alpha=prog(lt, 0, .3))
        reveal(base, tl('Paris, 1886–1888', F_SCRIPT, 86, GOLD), W / 2, 470, eo(prog(lt, .5, 1.6)))
        rain(base, t, .35)
    elif i == 6:
        base = solid(INDIGO)
        base.alpha_composite(Image.new('RGBA', (W // 2, H), (22, 30, 70, 255)), (0, 0))
        hc = hiro_card(700)
        pa = back(prog(lt, 0, .6), 1.2); pb = back(prog(lt, .15, .75), 1.2)
        place(base, hc, lerp(-500, 285, pa), 870, .88, lerp(-12, -3, pa))
        # 梵谷畫心：去飽和 → 掃過變鮮豔
        k = ('vgin', 700)
        if k not in _card:
            _card[k] = card('vgin', VG_INNER, 700)
            dull = ImageEnhance.Color(VG_INNER).enhance(.35)
            dull = ImageEnhance.Brightness(dull).enhance(.92)
            _card[('vgin_d', 700)] = card('vgin_d', dull, 700)
        full, dul = _card[k], _card[('vgin_d', 700)]
        sw = eio(prog(lt, 2.0, 3.6))
        vgc = dul.copy()
        if sw > 0:
            xcut = int(vgc.width * sw)
            vgc.paste(full.crop((0, 0, xcut, vgc.height)), (0, 0))
            if sw < 1:
                ImageDraw.Draw(vgc).line((xcut, 40, xcut, vgc.height - 40), fill=(255, 240, 200, 255), width=8)
        place(base, vgc, lerp(W + 500, 800, pb), 870, .88, lerp(12, 3, pb))
        place(base, tl('木版畫', F_SERIF, 44, CREAM), 285, 380, alpha=prog(lt, .6, 1))
        place(base, tl('1857', F_CORM, 60, GOLD), 285, 320, alpha=prog(lt, .6, 1))
        place(base, tl('油畫', F_SERIF, 44, CREAM), 800, 380, alpha=prog(lt, .8, 1.2))
        place(base, tl('1887', F_CORM, 60, GOLD), 800, 320, alpha=prog(lt, .8, 1.2))
        pv = prog(lt, .9, 1.2)
        if pv > 0:
            vs = Image.new('RGBA', (150, 150), (0, 0, 0, 0))
            ImageDraw.Draw(vs).ellipse((5, 5, 145, 145), fill=VERM + (255,))
            ImageDraw.Draw(vs).text((75, 75), 'VS', font=font(F_CORM, 64), fill=CREAM, anchor='mm')
            place(base, vs, W / 2 + 22, 870, lerp(0, 1, back(pv, 2.5)))
        if sw > .95:
            place(base, tl('更鮮豔', F_SERIF, 64, GOLD, 3, (10, 10, 20)), 800, 1330, lerp(1.4, 1, eo(prog(lt, 3.5, 3.8))), alpha=prog(lt, 3.5, 3.8))
        rain(base, t, .3)
    elif i in (7, 8):
        cx, cy, s = vg_cam(t)
        if i == 7:
            k = min(len(VEO_G), max(1, int(lt * 30) + 1))
            base = Image.open(VEO_G[k - 1]).convert('RGBA')
        else:
            base = camera(VG_P, cx, cy, s).convert('RGBA')
        if i == 7:
            pl = prog(lt, 2.4, 2.8)
            place(base, tl('邊框', F_SERIF, 120, CREAM, 5, (20, 10, 10)), W / 2, 420, lerp(1.5, 1, eo(pl)), alpha=pl)
            p = 0
            if p > 0:
                # 畫心外框描線
                x0 = (VG_INNER_BOX[0] - cx) * s + W / 2; x1 = (VG_INNER_BOX[2] - cx) * s + W / 2
                y0 = (VG_INNER_BOX[1] - cy) * s + H / 2; y1 = (VG_INNER_BOX[3] - cy) * s + H / 2
                pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]
                segs = [math.dist(pts[k], pts[k + 1]) for k in range(4)]
                tot = sum(segs) * p
                lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(lay)
                for k in range(4):
                    if tot <= 0: break
                    q = min(1, tot / segs[k]); tot -= segs[k]
                    a_, b_ = pts[k], pts[k + 1]
                    dd.line((a_, (lerp(a_[0], b_[0], q), lerp(a_[1], b_[1], q))), fill=GOLD + (255,), width=10)
                base.alpha_composite(lay)
                pl = prog(lt, 2.4, 2.8)
                place(base, tl('邊框', F_SERIF, 120, CREAM, 5, (20, 10, 10)), W / 2, 420, lerp(1.5, 1, eo(pl)), alpha=pl)
        else:
            cols = [VERM, (40, 120, 70), VERM, (40, 120, 70)]
            for k, ch in enumerate('抄來的字'):
                p = prog(lt, .7 + k * .35, .95 + k * .35)
                if p <= 0: continue
                bx = Image.new('RGBA', (230, 230), (0, 0, 0, 0))
                ImageDraw.Draw(bx).rounded_rectangle((8, 8, 222, 222), 18, fill=CREAM + (245,))
                ImageDraw.Draw(bx).text((115, 112), ch, font=font(F_SERIF, 150), fill=cols[k], anchor='mm')
                place(base, bx, 760, 360 + k * 245, lerp(1.6, 1, back(p, 2)), lerp(-10, (k % 2) * 6 - 3, eo(p)), alpha=min(1, p * 2))
        shade_bottom(base)
        if i == 7:
            credit(base, 'AI 動畫示意（Gemini Veo）｜原作：梵谷《雨中的橋（仿廣重）》1887', False)
        else:
            credit(base, '原作：梵谷《雨中的橋（仿廣重）》1887，梵谷美術館；Wikimedia Commons（公有領域）', False)
    else:  # 9
        base = solid(CREAM); light = True
        reveal(base, tl('Which one?', F_SCRIPT, 140, (120, 30, 22)), W / 2, 300, eo(prog(lt, .1, 1.0)))
        pa = back(prog(lt, .2, .8), 1.3); pb = back(prog(lt, .4, 1.0), 1.3)
        sway = math.sin(lt * 1.6) * 1.2
        place(base, hiro_card(560), 300, lerp(H + 600, 830, pa), .95, -7 + sway)
        place(base, card('vgin', VG_INNER, 560), 780, lerp(H + 600, 830, pb), .95, 7 - sway)
        pv = prog(lt, 1.0, 1.3)
        if pv > 0:
            vs = Image.new('RGBA', (150, 150), (0, 0, 0, 0))
            ImageDraw.Draw(vs).ellipse((5, 5, 145, 145), fill=VERM + (255,))
            ImageDraw.Draw(vs).text((75, 75), 'VS', font=font(F_CORM, 64), fill=CREAM, anchor='mm')
            place(base, vs, W / 2 + 0, 830, back(pv, 2.5))
        for k, (txt, x) in enumerate([('廣重原作', 300), ('梵谷版本', 780)]):
            p = prog(lt, 1.6 + k * .2, 1.9 + k * .2)
            if p <= 0: continue
            ch = Image.new('RGBA', (330, 100), (0, 0, 0, 0))
            ImageDraw.Draw(ch).rounded_rectangle((4, 4, 326, 96), 48, fill=INK + (240,))
            ImageDraw.Draw(ch).text((165, 50), txt, font=font(F_SANS, 42), fill=CREAM, anchor='mm')
            place(base, ch, x, 1250, lerp(.5, 1, back(p, 2)), alpha=p)
        pc = prog(lt, 2.4, 2.8)
        if pc > 0:
            pul = 1 + .04 * math.sin((lt - 2.4) * 5)
            place(base, tl('留言告訴我 ↓', F_SERIF, 46, VERM), W / 2, 1360, pul, alpha=pc)

    # ---------- 轉場（疊在新場景開頭） ----------
    if i == 1 and lt < .45:      # 圓形擴散
        prev = frame_cache_prev(fi, T[1])
        m = Image.new('L', (W, H), 0)
        r = eio(lt / .45) * 1250
        ImageDraw.Draw(m).ellipse((W / 2 - r, 900 - r, W / 2 + r, 900 + r), fill=255)
        prev.paste(base, (0, 0), m); base = prev
    if i in (2, 5, 9) and lt < .4 and i != 2:
        pass
    if i == 2 and lt < .5:       # 推進穿越：前一場放大淡出
        prev = frame_cache_prev(fi, T[2])
        x = eio(lt / .5)
        z = prev.resize((int(W * (1 + 1.6 * x)), int(H * (1 + 1.6 * x))), Image.BILINEAR)
        z = z.crop(((z.width - W) // 2, int((z.height - H) * 0.54), (z.width - W) // 2 + W, int((z.height - H) * 0.54) + H))
        z.putalpha(int(255 * (1 - x)))
        base.alpha_composite(z)
    if i in (4, 6) and lt < .4:  # 色塊掃過（直向）
        x = eio(lt / .4)
        prev = frame_cache_prev(fi, T[i])
        y = int(H * x)
        prev.paste(base.crop((0, 0, W, y)), (0, 0))
        ImageDraw.Draw(prev).rectangle((0, y - 22, W, y), fill=GOLD + (255,))
        base = prev
    if i == 5 and lt < .45:      # 圓形擴散（紅）
        prev = frame_cache_prev(fi, T[5])
        m = Image.new('L', (W, H), 0)
        r = eio(lt / .45) * 1250
        ImageDraw.Draw(m).ellipse((W / 2 - r, 880 - r, W / 2 + r, 880 + r), fill=255)
        prev.paste(base, (0, 0), m); base = prev
    if i == 3 and lt < .5:       # Veo → 原作 溶接
        prev = frame_cache_prev(fi, T[3])
        prev.putalpha(int(255 * (1 - eio(lt / .5))))
        base.alpha_composite(prev)
    if i == 8 and lt < .5:       # Veo → 原作 溶接
        prev = frame_cache_prev(fi, T[8])
        prev.putalpha(int(255 * (1 - eio(lt / .5))))
        base.alpha_composite(prev)
    if i == 7 and lt < .4:       # 左右開門
        x = eio(lt / .4)
        prev = frame_cache_prev(fi, T[7])
        half = int(W / 2 * (1 - x))
        prev2 = base.copy()
        prev2.paste(prev.crop((0, 0, W // 2, H)), (-int(W / 2 * x), 0))
        prev2.paste(prev.crop((W // 2, 0, W, H)), (W // 2 + int(W / 2 * x), 0))
        base = prev2
    if i == 9 and lt < .45:      # 圓形擴散（米）
        prev = frame_cache_prev(fi, T[9])
        m = Image.new('L', (W, H), 0)
        r = eio(lt / .45) * 1250
        ImageDraw.Draw(m).ellipse((W / 2 - r, 830 - r, W / 2 + r, 830 + r), fill=255)
        prev.paste(base, (0, 0), m); base = prev

    # 蓋章震動
    sh = 0
    if i == 0: sh = 14 * max(0, 1 - (lt - 2.55) / .25) if 2.55 <= lt < 2.8 else 0
    if i == 4: sh = 12 * max(0, 1 - (lt - .45) / .25) if .45 <= lt < .7 else 0
    if sh:
        base = base.transform(base.size, Image.AFFINE, (1, 0, math.sin(fi * 2.3) * sh, 0, 1, math.cos(fi * 1.7) * sh), Image.BILINEAR, fillcolor=(0, 0, 0, 255))

    if ui:
        chrome(base, t, light)
        subtitle(base, i, t, light)
    return base

_prev_cache = {}
def frame_cache_prev(fi, tstart):
    """轉場用：取上一場最後一格（凍結）——簡化成上一場在 tstart-1 格的畫面"""
    k = tstart
    if k not in _prev_cache:
        pf = int(round(tstart * FPS)) - 1
        _prev_cache[k] = frame_noui(pf)
    return _prev_cache[k].copy()

def frame_noui(fi):
    return frame(fi, ui=False)

if __name__ == '__main__':
    a, b, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    with open(out, 'wb') as fo:
        for fi in range(a, b):
            fo.write(frame(fi).convert('RGB').tobytes())
