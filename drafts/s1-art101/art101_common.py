"""藝術101 S1 紙卡版共用（2026-12-09 定版）。照 drafts/s1-bubbletea/bt_common.py 的結構改寫。
新集數：from art101_common import *，寫 SC、T、DUR、CRED、TITLE、LIGHT、ep，最後 run(globals())。

頻道視覺（寫進 README）
- 配色：靛藍 IND #1B2556、米白 CR #EFE4CC、墨黑 INK #121214、朱紅 RED #A8281E、金箔 GOLD #D6AC68、苔綠 GRN #1F3B2D；每句換一個底色。
- 背景粒子：金色顏料粉塵＋短筆觸，慢慢往上飄（pigment_bg）。
- 示意圖：放大鏡局部（loupe）、視線圖（sight_diagram）、年份卡（year_card）、器物小圖示（icon_*）、A vs B 二選一（vs_cards）、印章（stamp）。
- 名畫用金框紙卡（frame_card），其他照片用白邊紙卡（pcard）。
- 頂欄：● 集名｜藝術101。"""
import sys, os, math, random, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 's1-paper'))
import reference_b2_05_render as R
from reference_b2_05_render import *
from PIL import Image, ImageDraw, ImageFilter

FD = os.path.join(HERE, '..', 's1-bubbletea', 'fonts')
GV = FD + '/GreatVibes.ttf'; CI = FD + '/CormorantIt.ttf'
IND = (27, 37, 86); CR = (239, 228, 204); INK = (18, 18, 20); RED = (168, 40, 30)
GOLD = (214, 172, 104); GRN = (31, 59, 45); WH = (255, 255, 255); PA = (251, 246, 238)
DARK = {IND: (12, 18, 48), CR: (150, 120, 80), INK: (0, 0, 0), RED: (90, 14, 10), GRN: (10, 26, 18)}
DISC = {IND: (46, 58, 120), CR: (226, 210, 178), INK: (38, 38, 44), RED: (132, 28, 20), GRN: (44, 80, 62)}
CHANNEL = '藝術101'


def _wrap(txt, f, mw, d):
    """字幕換行：數字與英文連在一起不拆。"""
    import re
    toks = re.findall(r'[0-9A-Za-z.,]+|.', txt); out, cur = [], ''
    for tk in toks:
        if d.textlength(cur + tk, font=f) > mw and cur: out.append(cur); cur = tk
        else: cur += tk
    if cur: out.append(cur)
    return out
R.wrap = _wrap


def ph(name):
    return Image.open(os.path.join(HERE, 'ph', name + '.jpg')).convert('RGB')


_pc = {}
def pcard(name, h, m=18, crop=None, col=PA):
    """白邊紙卡（照片）。crop=(x,y,w,h) 以原圖像素裁切。"""
    k = (name, h, m, crop, col)
    if k not in _pc:
        im = ph(name)
        if crop: im = im.crop((crop[0], crop[1], crop[0] + crop[2], crop[1] + crop[3]))
        w = int(im.width * h / im.height); im = im.resize((w, h), Image.LANCZOS)
        c = Image.new('RGBA', (w + 2 * m, h + 2 * m), col + (255,)); c.paste(im, (m, m))
        sh = Image.new('RGBA', (c.width + 120, c.height + 120), (0, 0, 0, 0)); sh.paste((0, 0, 0, 130), (60, 76), c.getchannel('A'))
        sh = sh.filter(ImageFilter.GaussianBlur(22)); sh.alpha_composite(c, (60, 60)); _pc[k] = sh
    return _pc[k]


def frame_card(name, h, crop=None):
    """名畫專用：金框（外金、內細暗線）紙卡。"""
    k = ('F', name, h, crop)
    if k not in _pc:
        im = ph(name)
        if crop: im = im.crop((crop[0], crop[1], crop[0] + crop[2], crop[1] + crop[3]))
        w = int(im.width * h / im.height); im = im.resize((w, h), Image.LANCZOS); m = 26
        c = Image.new('RGBA', (w + 2 * m, h + 2 * m), GOLD + (255,)); d = ImageDraw.Draw(c)
        d.rectangle((6, 6, w + 2 * m - 7, h + 2 * m - 7), outline=(160, 120, 62, 255), width=4)
        d.rectangle((m - 5, m - 5, m + w + 4, m + h + 4), fill=(70, 50, 24, 255)); c.paste(im, (m, m))
        sh = Image.new('RGBA', (c.width + 120, c.height + 120), (0, 0, 0, 0)); sh.paste((0, 0, 0, 140), (60, 78), c.getchannel('A'))
        sh = sh.filter(ImageFilter.GaussianBlur(22)); sh.alpha_composite(c, (60, 60)); _pc[k] = sh
    return _pc[k]


def pill(txt, bg=INK, fg=WH, size=40):
    f = font(SANS, size); b = f.getbbox(txt); w = b[2] - b[0] + 70; h = size + 44
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=bg + (255,)); d.text((w / 2, h / 2), txt, font=f, fill=fg, anchor='mm'); return im


def script(txt, col, size=110): return TL_(txt, GV, size, col)
def corm(txt, col, size=80): return TL_(txt, CI, size, col)


def pigment_bg(b, t, col=GOLD, n=30, seed=7, a=70):
    """背景粒子：顏料粉塵（小點）＋短筆觸，慢慢上飄、轉動。"""
    r = random.Random(seed); lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(n):
        x = r.random() * W + math.sin(t * .6 + k) * 18; sp = 14 + r.random() * 30
        y = (r.random() * H * 1.2 - t * sp) % (H + 100) - 50; s = 4 + r.random() * 12
        if k % 3 == 0:  # 筆觸
            ang = r.random() * math.pi + t * .3 * (1 if k % 2 else -1); L = s * 2.6
            d.line((x - L * math.cos(ang), y - L * math.sin(ang), x + L * math.cos(ang), y + L * math.sin(ang)),
                   fill=col + (a,), width=max(3, int(s * .7)))
        else:
            d.ellipse((x - s * .6, y - s * .6, x + s * .6, y + s * .6), fill=col + (a,))
    b.alpha_composite(lay)


def bg(col, t, pc=None):
    b = solid(col); pigment_bg(b, t, pc or (GOLD if col != CR else (180, 140, 90))); return b


def circle_draw(b, cx, cy, rx, ry, p, col=RED, w=10):
    if p <= 0: return
    d = ImageDraw.Draw(b); n = int(80 * p)
    pts = [(cx + rx * math.cos(-1.9 + 6.6 * k / 80) * (1 + .04 * math.sin(k * .4)), cy + ry * math.sin(-1.9 + 6.6 * k / 80)) for k in range(n + 1)]
    if len(pts) > 1: d.line(pts, fill=col, width=w, joint='curve')


def arrow(b, x0, y0, x1, y1, p, col=WH, w=10, head=30, dash=0):
    """畫箭頭（p=0~1 長出來）；dash>0 為虛線。"""
    if p <= 0: return
    d = ImageDraw.Draw(b); xe, ye = lerp(x0, x1, p), lerp(y0, y1, p); L = math.hypot(xe - x0, ye - y0)
    if dash:
        n = int(L // (dash * 2))
        for k in range(n + 1):
            a0 = k * dash * 2 / max(L, 1); a1 = min(1, (k * dash * 2 + dash) / max(L, 1))
            d.line((lerp(x0, xe, a0), lerp(y0, ye, a0), lerp(x0, xe, a1), lerp(y0, ye, a1)), fill=col, width=w)
    else:
        d.line((x0, y0, xe, ye), fill=col, width=w)
    if p >= .98:
        ang = math.atan2(y1 - y0, x1 - x0)
        d.polygon([(x1, y1), (x1 - head * math.cos(ang - .45), y1 - head * math.sin(ang - .45)),
                   (x1 - head * math.cos(ang + .45), y1 - head * math.sin(ang + .45))], fill=col)


def loupe(b, name, crop, cx, cy, r, p, zoom_src=None, ring=GOLD):
    """放大鏡示意：圓形局部＋金色鏡框＋把手。crop=(x,y,w,h)。"""
    if p <= 0: return
    rr = max(2, int(r * back(p)))
    im = ph(name).crop((crop[0], crop[1], crop[0] + crop[2], crop[1] + crop[3])).resize((2 * rr, 2 * rr), Image.LANCZOS)
    m = Image.new('L', (2 * rr, 2 * rr), 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * rr - 1, 2 * rr - 1), fill=255)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    hx, hy = cx + rr * .72, cy + rr * .72
    d.line((hx, hy, hx + rr * .6, hy + rr * .6), fill=INK + (255,), width=max(8, rr // 5))
    d.ellipse((cx - rr - 14, cy - rr - 14, cx + rr + 14, cy + rr + 14), fill=ring + (255,))
    lay.paste(im, (int(cx - rr), int(cy - rr)), m)
    d.ellipse((cx - rr * .7, cy - rr * .75, cx - rr * .3, cy - rr * .45), fill=(255, 255, 255, 60))
    b.alpha_composite(lay)


def year_card(yr, sub, col=RED, w=420, h=300):
    c = paper(w, h).copy(); d = ImageDraw.Draw(c)
    d.text((c.width / 2, c.height / 2 - 30), str(yr), font=font(SER, 130), fill=col, anchor='mm')
    d.text((c.width / 2, c.height / 2 + 80), sub, font=font(SANS, 40), fill=INK, anchor='mm')
    return c


def vs_cards(b, a_txt, b_txt, p, cy=900, col_a=IND, col_b=RED):
    """A vs B 二選一卡（結尾提問用）。"""
    for k, (txt, x0, x1, rot, col) in enumerate([(a_txt, -400, 290, -5, col_a), (b_txt, 1500, 790, 5, col_b)]):
        q = back(pr(p, k * .15, k * .15 + .45))
        if q <= 0: continue
        x = lerp(x0, x1, q); c = paper(420, 300); place(b, c, x, cy, 1, rot)
        fs = 64 if len(txt) <= 5 else 52; f = font(BLK, fs); lines = _wrap(txt, f, 360, ImageDraw.Draw(c))
        for j, L in enumerate(lines):
            place(b, TL_(L, BLK, fs, col), x, cy - (len(lines) - 1) * 40 + j * 80, 1, rot)
    place(b, TL_('VS', BLK, 100, WH, 5, INK), 540, cy, 1 + .06 * math.sin(p * 30), 0, eo(pr(p, .5, .7)))


# ---------- 器物小圖示（自己畫的示意圖） ----------
def icon_globe(col=GOLD, line=INK, celestial=False, s=1.0):
    r = int(110 * s); im = Image.new('RGBA', (2 * r + 60, 2 * r + 110), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cx, cy = r + 30, r + 20
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (255,), outline=line + (255,), width=6)
    for k in (-.5, 0, .5): d.arc((cx - r * abs(1 - abs(k) * 1.2) - 2, cy - r, cx + r * abs(1 - abs(k) * 1.2) + 2, cy + r), 0, 360, fill=line + (160,), width=3)
    for k in (-.5, 0, .5): d.line((cx - r * math.sqrt(1 - k * k), cy + r * k, cx + r * math.sqrt(1 - k * k), cy + r * k), fill=line + (160,), width=3)
    if celestial:
        rr = random.Random(3)
        for _ in range(9):
            a, q = rr.random() * 6.28, rr.random() * .8 * r; x, y = cx + q * math.cos(a), cy + q * math.sin(a)
            d.regular_polygon((x, y, 9), 5, fill=WH + (255,))
    d.arc((cx - r - 20, cy - r - 20, cx + r + 20, cy + r + 20), 200, 340, fill=line + (255,), width=6)
    d.line((cx, cy + r, cx, cy + r + 50), fill=line + (255,), width=10); d.rectangle((cx - 60, cy + r + 50, cx + 60, cy + r + 66), fill=line + (255,))
    return im


def icon_lute(col=(176, 112, 58), line=INK, s=1.0):
    im = Image.new('RGBA', (int(260 * s), int(420 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); k = s
    d.ellipse((20 * k, 150 * k, 240 * k, 400 * k), fill=col + (255,), outline=line + (255,), width=6)
    d.ellipse((105 * k, 240 * k, 155 * k, 290 * k), fill=line + (255,))
    d.polygon([(115 * k, 160 * k), (145 * k, 160 * k), (138 * k, 30 * k), (122 * k, 30 * k)], fill=line + (255,))
    d.polygon([(122 * k, 30 * k), (138 * k, 30 * k), (180 * k, 0), (160 * k, 0)], fill=line + (255,))
    for j in range(4): d.line((120 * k + j * 7 * k, 40 * k, 115 * k + j * 10 * k, 370 * k), fill=(250, 240, 220, 230), width=2)
    return im


def icon_book(col=RED, line=INK, s=1.0):
    im = Image.new('RGBA', (int(300 * s), int(220 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); k = s
    d.polygon([(10 * k, 30 * k), (150 * k, 50 * k), (150 * k, 210 * k), (10 * k, 190 * k)], fill=PA + (255,), outline=line + (255,))
    d.polygon([(290 * k, 30 * k), (150 * k, 50 * k), (150 * k, 210 * k), (290 * k, 190 * k)], fill=PA + (255,), outline=line + (255,))
    for j in range(5):
        y = 70 + j * 24
        d.line((30 * k, y * k, 130 * k, (y + 14) * k), fill=(120, 110, 100, 255), width=4); d.line((170 * k, (y + 14) * k, 270 * k, y * k), fill=(120, 110, 100, 255), width=4)
    d.line((150 * k, 50 * k, 150 * k, 210 * k), fill=col + (255,), width=8)
    return im


def icon_eye(col=WH, s=1.0):
    im = Image.new('RGBA', (int(220 * s), int(130 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); k = s
    d.polygon([(10 * k, 65 * k), (110 * k, 5 * k), (210 * k, 65 * k), (110 * k, 125 * k)], fill=col + (255,))
    d.ellipse((75 * k, 30 * k, 145 * k, 100 * k), fill=INK + (255,)); d.ellipse((95 * k, 45 * k, 112 * k, 62 * k), fill=WH + (255,))
    return im


# ---------- 頂欄、出處、render ----------
def credit_line(b, CRED, keys, light):
    """左上角：作者｜標題｜授權｜Wikimedia Commons。自己畫的示意圖不標。"""
    if not keys: return
    txt = CRED[keys[-1]]
    if 'Wikimedia' not in txt and '示意' not in txt: txt += '｜Wikimedia Commons'
    f = font(SANS, 22); d = ImageDraw.Draw(b)
    while d.textlength(txt, font=f) > W - 112 and len(txt) > 20: txt = txt[:-2]
    d.text((56, 166), txt, font=f, fill=(40, 30, 22, 210) if light else (235, 225, 205, 210))


def run(g):
    """g = 集數檔的 globals()：需要 SC、T、DUR、CRED、TITLE、LIGHT、ep。"""
    SC, T, DUR, CRED, TITLE, LIGHT = g['SC'], g['T'], g['DUR'], g['CRED'], g['TITLE'], g['LIGHT']
    R.T = T; R.LINES = [(l['zh'], l['en'], l['hl']) for l in g['ep']['lines']]

    def chrome(base, light):
        col = (40, 30, 22, 220) if light else (255, 255, 255, 215); d = ImageDraw.Draw(base); f = font(SANS, 28)
        d.text((56, 104), '● ' + TITLE, font=f, fill=col)
        d.text((W - 56 - d.textlength(CHANNEL, font=f), 104), CHANNEL, font=f, fill=col)
        d.line((56, 150, W - 56, 150), fill=col[:3] + (90,), width=2)

    def render(t):
        t = min(t, DUR - .001); i = max(k for k in range(len(T)) if T[k] <= t)
        base, keys = SC[i](t); lt = t - T[i]
        if i > 0 and lt < .4:
            prev, _ = SC[i - 1](T[i] - .001); p = eio(lt / .4); r = int(lerp(0, 1400, p))
            m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).ellipse((540 - r, 960 - r, 540 + r, 960 + r), fill=255)
            prev.paste(base, (0, 0), m); base = prev
        chrome(base, LIGHT[i]); R.subtitle(base, i, t, LIGHT[i]); credit_line(base, CRED, keys, LIGHT[i])
        return base.convert('RGB')

    if sys.argv[1] == 'thumbs':
        ts = [float(x) for x in sys.argv[2].split(',')]; ims = [render(x).resize((270, 480)) for x in ts]
        sheet = Image.new('RGB', (270 * 8, 480 * ((len(ims) + 7) // 8)))
        [sheet.paste(im, ((k % 8) * 270, (k // 8) * 480)) for k, im in enumerate(ims)]; sheet.save(sys.argv[3])
    else:
        a, b_, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
        with open(out, 'wb') as f:
            for n in range(a, b_): f.write(render(n / FPS).tobytes())
