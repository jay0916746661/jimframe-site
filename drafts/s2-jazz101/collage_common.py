"""S2 拼貼雜誌風共用（複製自 ../s2-art101/collage_common.py，照片改讀本資料夾 ph/）。
身分：真實紙張紋理底、半色調紙片（白紙邊＋撕邊）、勒索信大標、打字機字、螢光筆、膠帶、藍色手繪記號；
12 fps 逐格、每格微抖；紙片「啪」一下落定不回彈；換頁直接切。強調色只用電光藍 #2B2BE0。
新集數：from collage_common import *，寫 PAGES（每頁一個函式）、T、DUR、HEAD、CRED、ep，最後 run(globals())。"""
import sys, os, math, random, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance

W, H, FPS = 1080, 1920, 12
HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = (236, 229, 214); INK = (24, 22, 20); BLUE = (43, 43, 224); WHITE = (252, 250, 244)
NEWS = (214, 208, 194); YEL = (246, 226, 64); KRAFT = (196, 160, 112)
G = '/usr/share/fonts/truetype/google-fonts/ofl/' if os.path.isdir('/usr/share/fonts/truetype/google-fonts/ofl/') else os.environ.get('GF_DIR', os.path.join(HERE, 'fonts/'))
F_ANTON = G + 'anton/Anton-Regular.ttf'; F_ARCH = G + 'archivoblack/ArchivoBlack-Regular.ttf'
F_BIT = G + 'bitter/Bitter[wght].ttf'; F_GEL = G + 'gelasio/Gelasio[wght].ttf'; F_CARDO = G + 'cardo/Cardo-Bold.ttf'
F_MONO = G + 'anonymouspro/AnonymousPro-Bold.ttf'; F_MONO_R = G + 'anonymouspro/AnonymousPro-Regular.ttf'
F_DJS = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
F_ZH = '/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'; F_ZHB = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
F_ZHS = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
RANSOM_FONTS = [F_ANTON, F_ARCH, F_BIT, F_GEL, F_CARDO, F_DJS]
_f = {}


def font(p, s):
    k = (p, s)
    if k not in _f:
        try: _f[k] = ImageFont.truetype(p, s, index=3) if p.endswith('.ttc') else ImageFont.truetype(p, s)
        except Exception: _f[k] = ImageFont.truetype(p, s)
    return _f[k]


def cl(x, a=0., b=1.): return max(a, min(b, x))
def pr(t, a, b): return cl((t - a) / (b - a)) if b > a else float(t >= a)
def lerp(a, b, x): return a + (b - a) * x


# ---------- 紙張紋理（程式生成：雜訊＋低頻污漬＋纖維線＋一道摺痕） ----------
def make_paper(seed=5):
    r = np.random.default_rng(seed)
    base = np.ones((H, W, 3), np.float32) * np.array(PAPER, np.float32)
    base += r.normal(0, 5, (H, W, 1))
    low = Image.fromarray((r.random((H // 40, W // 40)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(30))
    lo = np.asarray(low, np.float32)[..., None] / 255 - .5
    base += lo * np.array([22, 26, 34], np.float32) * -1
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert('RGBA'); d = ImageDraw.Draw(im)
    rr = random.Random(seed)
    for _ in range(260):
        x, y = rr.random() * W, rr.random() * H; a = rr.random() * 6.28; L = 6 + rr.random() * 22
        d.line((x, y, x + L * math.cos(a), y + L * math.sin(a)), fill=(150, 130, 100, 40), width=1)
    fold = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(fold).line((0, 1230, W, 1150), fill=(255, 255, 255, 50), width=3)
    ImageDraw.Draw(fold).line((0, 1233, W, 1153), fill=(120, 100, 70, 40), width=2)
    im.alpha_composite(fold)
    return im
PAPER_IM = None


# ---------- 半色調、撕邊紙片 ----------
def halftone(im, w, cell=7, ink=INK, paper=WHITE, gray_mix=.28, contrast=1.35):
    """彩色照片 → 網點（墨點大小依暗度），底下墊一點淡灰調保留可讀性。"""
    h = int(im.height * w / im.width); g = ImageOps.grayscale(im.resize((w, h), Image.LANCZOS))
    g = ImageOps.autocontrast(g, cutoff=1); g = g.point(lambda v: int(255 * (v / 255) ** .6)); ga = np.asarray(g, np.float32) / 255
    sm = np.asarray(g.resize((max(1, w // cell), max(1, h // cell)), Image.BOX), np.float32) / 255
    rad = cell * .74 * np.sqrt(1 - sm)
    yy, xx = np.mgrid[0:h, 0:w]; cy, cx = np.minimum(yy // cell, sm.shape[0] - 1), np.minimum(xx // cell, sm.shape[1] - 1)
    dy = yy % cell - cell / 2 + .5; dx = xx % cell - cell / 2 + .5
    dot = (dx * dx + dy * dy) < rad[cy, cx] ** 2
    pap = np.array(paper, np.float32); ik = np.array(ink, np.float32)
    tone = pap * (1 - gray_mix * (1 - ga[..., None])) + ik * gray_mix * (1 - ga[..., None]) * 0
    out = np.where(dot[..., None], ik, tone)
    return Image.fromarray(out.astype(np.uint8))


def torn_mask(w, h, seed, rough=9, circle=False):
    r = random.Random(seed); m = Image.new('L', (w, h), 0); d = ImageDraw.Draw(m)
    if circle:
        pts = []
        for k in range(90):
            a = 6.283 * k / 90; rr = min(w, h) / 2 - rough - r.random() * rough
            pts.append((w / 2 + rr * math.cos(a), h / 2 + rr * math.sin(a)))
    else:
        pts = []
        for x in range(0, w, 14): pts.append((x, r.random() * rough))
        for y in range(0, h, 14): pts.append((w - r.random() * rough, y))
        for x in range(w, 0, -14): pts.append((x, h - r.random() * rough))
        for y in range(h, 0, -14): pts.append((r.random() * rough, y))
    d.polygon(pts, fill=255); return m


_cut = {}
def cutout(key, src, w, crop=None, seed=1, border=12, circle=False, tone='ht', cell=7):
    """紙片：src 照片 → 半色調（tone='ht'）或原色（'col'）→ 撕邊遮罩 → 外擴白紙邊 → 1px 灰邊 → 淺陰影。"""
    k = (key, w, crop, circle, tone, cell)
    if k in _cut: return _cut[k]
    im = Image.open(os.path.join(HERE, 'ph', src + '.jpg')).convert('RGB')
    if crop: im = im.crop((crop[0], crop[1], crop[0] + crop[2], crop[1] + crop[3]))
    if tone == 'ht': ph = halftone(im, w, cell)
    elif tone == 'blue': ph = halftone(im, w, cell, ink=BLUE)
    else:
        ph = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
        ph = ImageEnhance.Color(ph).enhance(.75)
    pw, phh = ph.size; m = torn_mask(pw, phh, seed, circle=circle)
    P = border + 8; c = Image.new('RGBA', (pw + 2 * P, phh + 2 * P), (0, 0, 0, 0))
    big = Image.new('L', c.size, 0); big.paste(m, (P, P)); big = big.filter(ImageFilter.MaxFilter(border * 2 + 1))
    edge = big.filter(ImageFilter.MaxFilter(3))
    c.paste((170, 165, 155, 255), (0, 0), edge); c.paste(WHITE + (255,), (0, 0), big)
    c.paste(ph, (P, P), m)
    sh = Image.new('RGBA', (c.width + 40, c.height + 40), (0, 0, 0, 0)); sh.paste((40, 30, 20, 70), (24, 28), c.getchannel('A'))
    sh = sh.filter(ImageFilter.GaussianBlur(6)); sh.alpha_composite(c, (12, 12)); _cut[k] = sh
    return sh


def tape(w=200, h=58, seed=1, col=(232, 222, 190)):
    r = random.Random(seed); m = Image.new('L', (w, h), 0); d = ImageDraw.Draw(m)
    pts = [(0, 0)] + [(w * k / 8, r.random() * 4) for k in range(9)] + [(w - r.random() * 8, h * k / 4) for k in range(5)] + \
          [(w * (8 - k) / 8, h - r.random() * 4) for k in range(9)] + [(r.random() * 8, h * (4 - k) / 4) for k in range(5)]
    d.polygon(pts, fill=170); im = Image.new('RGBA', (w, h), col + (0,)); im.putalpha(m); return im


def sticker(txt, f=None, size=40, bg=WHITE, fg=INK, pad=22, seed=1):
    """打字機標籤紙片。"""
    f = f or font(F_MONO, size); d0 = ImageDraw.Draw(Image.new('RGB', (1, 1)))
    lines = txt.split('\n'); ws = [d0.textlength(L, font=f) for L in lines]; lh = int(size * 1.25)
    w, h = int(max(ws) + pad * 2), lh * len(lines) + pad * 2 - int(size * .2)
    im = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0)); m = torn_mask(w, h, seed, rough=4)
    im.paste((40, 30, 20, 60), (8, 10), m); im = im.filter(ImageFilter.GaussianBlur(3))
    card = Image.new('RGBA', (w, h), bg + (255,)); d = ImageDraw.Draw(card)
    for j, L in enumerate(lines): d.text((pad, pad + j * lh), L, font=f, fill=fg)
    im.paste(card, (4, 4), m); return im


def ransom(txt, size=118, seed=1, accent_idx=None):
    """勒索信字：每個字母不同字體、不同底紙、不同角度。回傳每個字母的小紙片清單（依序貼上）。"""
    r = random.Random(seed); out = []
    for i, ch in enumerate(txt):
        if ch == ' ': out.append(None); continue
        fp = r.choice(RANSOM_FONTS); s = int(size * (.82 + r.random() * .34)); f = font(fp, s)
        bgc, fg = r.choice([(WHITE, INK), (NEWS, INK), (INK, WHITE), (WHITE, INK), (YEL, INK), (KRAFT, INK)])
        if accent_idx is not None and i == accent_idx: bgc, fg = BLUE, WHITE
        b = f.getbbox(ch); cw, chh = b[2] - b[0] + 26, b[3] - b[1] + 26
        c = Image.new('RGBA', (cw, chh), bgc + (255,)); ImageDraw.Draw(c).text((13 - b[0], 13 - b[1]), ch, font=f, fill=fg)
        c = c.rotate(r.uniform(-7, 7), Image.BICUBIC, expand=True)
        sh = Image.new('RGBA', (c.width + 12, c.height + 12), (0, 0, 0, 0)); sh.paste((30, 20, 10, 70), (6, 8), c.getchannel('A'))
        sh = sh.filter(ImageFilter.GaussianBlur(3)); sh.alpha_composite(c, (2, 2)); out.append(sh)
    return out


def place(base, im, cx, cy, rot=0., sc=1.):
    if im is None: return
    if abs(sc - 1) > 1e-3: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
    if abs(rot) > .05: im = im.rotate(rot, Image.BICUBIC, expand=True)
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


class Page:
    """一頁：記錄 frame 編號，所有紙片都經 put()，自動加逐格微抖＋落定。"""
    def __init__(self, t, t0, idx):
        self.t, self.lt, self.idx = t, t - t0, idx; self.f = int(round(t * FPS)); self.keys = []
        self.b = PAPER_IM.copy()

    def jit(self, sid, amt=2.):
        r = random.Random(self.f * 7919 + sid * 104729); return r.uniform(-amt, amt), r.uniform(-amt, amt), r.uniform(-.7, .7)

    def put(self, sid, im, cx, cy, rot, t0, key=None):
        """t0 之後出現；第一格放大 1.1（啪一下），之後落定＋每格微抖。"""
        if self.lt < t0 or im is None: return False
        n = int((self.lt - t0) * FPS); sc = 1.1 if n == 0 else 1.0
        dx, dy, dr = self.jit(sid); place(self.b, im, cx + dx, cy + dy, rot + dr, sc)
        if key: self.keys.append(key)
        return True

    def head(self, en, zh, seed, accent=None, y=250, size=118):
        """勒索信大標（每格貼一個字母）＋中文副標（黑字＋藍色螢光筆底）。"""
        L = ransom(en, size, seed, accent); xs = []; x = 0
        for c in L: xs.append(x); x += (c.width - 10) if c else 34
        if x > 880:
            size = int(size * 880 / x); L = ransom(en, size, seed, accent); xs = []; x = 0
            for c in L: xs.append(x); x += (c.width - 10) if c else int(34 * size / 118)
        x0 = (W - x) / 2; shown = int(self.lt * FPS) + 1
        for i, c in enumerate(L[:shown]):
            if c is None: continue
            dx, dy, dr = self.jit(500 + i, 1.2); place(self.b, c, x0 + xs[i] + c.width / 2 + dx, y + dy + (i % 2) * 8, dr)
        if self.lt > .35:
            f = font(F_ZH, 54); d = ImageDraw.Draw(self.b); tw = d.textlength(zh, font=f)
            hl = Image.new('RGBA', (int(tw + 40), 46), BLUE + (90,)); place(self.b, hl, W / 2 + 6, y + 126, -1)
            d.text((W / 2, y + 112), zh, font=f, fill=INK, anchor='mm')

    def mark_circle(self, cx, cy, rx, ry, t0, dur=.6, col=BLUE, w=9, seed=3):
        p = pr(self.lt, t0, t0 + dur)
        if p <= 0: return
        r = random.Random(seed); n = int(70 * p); d = ImageDraw.Draw(self.b)
        pts = [(cx + rx * math.cos(-2 + 6.9 * k / 70) * (1 + .05 * math.sin(k * .5 + seed)), cy + ry * math.sin(-2 + 6.9 * k / 70) * (1 + .04 * math.cos(k * .3))) for k in range(n + 1)]
        jx, jy, _ = self.jit(900 + seed, 1.5)
        if len(pts) > 1: d.line([(x + jx, y + jy) for x, y in pts], fill=col, width=w, joint='curve')

    def mark_arrow(self, x0, y0, x1, y1, t0, dur=.5, col=BLUE, w=8, seed=4):
        p = pr(self.lt, t0, t0 + dur)
        if p <= 0: return
        d = ImageDraw.Draw(self.b); n = 24; r = random.Random(seed)
        pts = [(lerp(x0, x1, k / n) + math.sin(k * .7 + seed) * 5, lerp(y0, y1, k / n) + math.cos(k * .5) * 5) for k in range(int(n * p) + 1)]
        if len(pts) > 1: d.line(pts, fill=col, width=w, joint='curve')
        if p >= 1:
            a = math.atan2(y1 - y0, x1 - x0)
            for s in (.5, -.5): d.line((x1, y1, x1 - 46 * math.cos(a + s), y1 - 46 * math.sin(a + s)), fill=col, width=w)

    def stamp(self, txt, cx, cy, t0, rot=-8, col=BLUE, size=96):
        if self.lt < t0: return
        f = font(F_ZH, size); b = f.getbbox(txt); w, h = b[2] - b[0] + 70, b[3] - b[1] + 60
        im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((4, 4, w - 5, h - 5), 14, outline=col + (255,), width=8); d.text((w / 2, h / 2), txt, font=f, fill=col + (255,), anchor='mm')
        r = np.random.default_rng(len(txt)); a = np.asarray(im.getchannel('A'), np.float32) * (r.random((h, w)) > .18)
        im.putalpha(Image.fromarray(a.astype(np.uint8)))
        n = int((self.lt - t0) * FPS); place(self.b, im, cx, cy, rot, 1.25 if n == 0 else 1.0)

    def scan(self, x0, y0, x1, y1, t0, dur=1.2):
        p = pr(self.lt, t0, t0 + dur)
        if p <= 0 or p >= 1: return
        y = lerp(y0, y1, p); lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.rectangle((x0, y - 6, x1, y + 6), fill=(255, 255, 255, 150)); d.rectangle((x0, y - 30, x1, y - 6), fill=(180, 200, 255, 40))
        self.b.alpha_composite(lay)


def wrap_zh(txt, f, mw, d):
    import re
    toks = re.findall(r'[0-9A-Za-z.,]+|.', txt); out, cur = [], ''
    for tk in toks:
        if d.textlength(cur + tk, font=f) > mw and cur: out.append(cur); cur = tk
        else: cur += tk
    if cur: out.append(cur)
    for k in range(1, len(out)):
        while out[k] and out[k][0] in '，。、？！：；」）》':
            out[k - 1] += out[k][0]; out[k] = out[k][1:]
    return [o for o in out if o]


def subtitle_strip(b, zh, en, hl, lt, f_idx):
    """字幕：貼在一條撕邊白紙條上；重點字畫黃色螢光筆。"""
    if lt < .05: return
    f = font(F_ZHB, 52); fe = font(F_MONO_R, 30); d0 = ImageDraw.Draw(Image.new('RGB', (1, 1)))
    zl = wrap_zh(zh, f, 900, d0)
    words, cur, el = en.split(' '), '', []
    for w_ in words:
        n = (cur + ' ' + w_).strip()
        if d0.textlength(n, font=fe) > 900 and cur: el.append(cur); cur = w_
        else: cur = n
    el.append(cur)
    hh = 40 + len(zl) * 70 + len(el) * 38 + 20
    strip = Image.new('RGBA', (W - 60, hh), WHITE + (255,)); m = torn_mask(W - 60, hh, 77, rough=7); d = ImageDraw.Draw(strip)
    y = 30; pos = 0
    mark = [False] * len(zh)
    for h_ in hl:
        k = zh.find(h_)
        if k >= 0:
            for j in range(k, k + len(h_)): mark[j] = True
    for L in zl:
        x = (strip.width - d.textlength(L, font=f)) / 2
        for ch in L:
            cw = d.textlength(ch, font=f)
            if mark[pos]: d.rectangle((x - 2, y + 30, x + cw + 2, y + 62), fill=YEL)
            x += cw; pos += 1
        d.text(((strip.width - d.textlength(L, font=f)) / 2, y), L, font=f, fill=INK); y += 70
    for L in el:
        d.text(((strip.width - d.textlength(L, font=fe)) / 2, y + 4), L, font=fe, fill=(70, 64, 58)); y += 38
    out = Image.new('RGBA', strip.size, (0, 0, 0, 0)); out.paste(strip, (0, 0), m)
    sh = Image.new('RGBA', (out.width + 20, out.height + 20), (0, 0, 0, 0)); sh.paste((30, 20, 10, 60), (8, 10), out.getchannel('A'))
    sh = sh.filter(ImageFilter.GaussianBlur(4)); sh.alpha_composite(out, (2, 2))
    r = random.Random(f_idx * 31); place(b, sh, W / 2 + r.uniform(-1.5, 1.5), 1420 + hh / 2 + r.uniform(-1.5, 1.5), -.6 + r.uniform(-.3, .3))
    place(b, tape(150, 46, 3), 120, 1425, -24); place(b, tape(150, 46, 4), W - 120, 1425, 22)


def chrome(b, idx, n, series, credit):
    d = ImageDraw.Draw(b); f = font(F_MONO, 26)
    d.text((56, 70), series, font=f, fill=INK)
    t = f'P.{idx + 1:02d}/{n:02d}'; d.text((W - 56 - d.textlength(t, font=f), 70), t, font=f, fill=INK)
    for k in range(n):
        x = W / 2 - (n - 1) * 15 + k * 30; r = 7
        if k == idx: d.ellipse((x - r, 120 - r, x + r, 120 + r), fill=BLUE)
        else: d.ellipse((x - r, 120 - r, x + r, 120 + r), outline=INK, width=2)
    if credit:
        fc = font(F_ZHB, 22); txt = 'Work by ' + credit
        while d.textlength(txt, font=fc) > W - 112 and len(txt) > 20: txt = txt[:-2]
        d.text((56, 1858), txt, font=fc, fill=(70, 64, 58))


def run(g):
    global PAPER_IM
    PAPER_IM = make_paper()
    import collage_common as C; C.PAPER_IM = PAPER_IM
    PAGES, T, DUR, HEAD, CRED, ep, SERIES = g['PAGES'], g['T'], g['DUR'], g['HEAD'], g['CRED'], g['ep'], g['SERIES']

    def render(t):
        t = min(t, DUR - .001); i = max(k for k in range(len(T)) if T[k] <= t)
        p = Page(t, T[i], i); en, zh, seed, acc = HEAD[i]; p.head(en, zh, seed, acc)
        PAGES[i](p)
        l = ep['lines'][i]; subtitle_strip(p.b, l['zh'], l['en'], l['hl'], p.lt, p.f)
        chrome(p.b, i, len(T), SERIES, CRED.get(p.keys[-1]) if p.keys else '')
        return p.b.convert('RGB')

    if sys.argv[1] == 'thumbs':
        ts = [float(x) for x in sys.argv[2].split(',')]; ims = [render(x).resize((270, 480)) for x in ts]
        sheet = Image.new('RGB', (270 * 8, 480 * ((len(ims) + 7) // 8)))
        [sheet.paste(im, ((k % 8) * 270, (k // 8) * 480)) for k, im in enumerate(ims)]; sheet.save(sys.argv[3])
    else:
        a, b_, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
        with open(out, 'wb') as fo:
            for n in range(a, b_): fo.write(render(n / FPS).tobytes())
