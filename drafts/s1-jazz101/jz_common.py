"""爵士101 S1 紙卡版共用（2026-12-09）。照 drafts/s1-bubbletea/bt_common.py 的做法，換成爵士的配色、音符粒子、示意圖。
新集數：from jz_common import *，寫 ep（LINES）、T、DUR、CRED、TITLE、LIGHT、SC，最後 run(globals())。"""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 's1-paper'))
import reference_b2_05_render as R
from reference_b2_05_render import *
from PIL import Image, ImageDraw, ImageFilter

FD = os.path.join(HERE, '..', 's1-bubbletea', 'fonts') + '/'
GV = FD + 'GreatVibes.ttf'; CI = FD + 'CormorantIt.ttf'
SYM = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'   # 音符 ♪ ♫

# 配色（每句換一個底色）：午夜藍、銅金、米白、磚紅、墨、藍綠、銅棕
NV = (20, 30, 58); GOLD = (229, 169, 59); CR = (239, 228, 204); RED = (178, 58, 40)
INK = (18, 18, 20); TEAL = (22, 110, 120); BRASS = (140, 96, 40); NOTE = (229, 169, 59)


def _wrap(txt, f, mw, d):
    """字幕換行：數字與英文連在一起不拆。"""
    import re
    toks = re.findall(r'[0-9A-Za-z.,]+|.', txt); out, cur = [], ''
    for tk in toks:
        if d.textlength(cur + tk, font=f) > mw and cur: out.append(cur); cur = tk.lstrip()
        else: cur += tk
    if cur: out.append(cur)
    return out
R.wrap = _wrap

_pc = {}
def pcard(name, h, m=18, circle=False):
    k = (name, h, circle)
    if k not in _pc:
        im = Image.open(os.path.join(HERE, 'ph', name + '.jpg')).convert('RGB')
        if circle:
            s = min(im.size); im = im.crop(((im.width - s) // 2, 0, (im.width + s) // 2, s)).resize((h, h), Image.LANCZOS)
            c = Image.new('RGBA', (h + 2 * m, h + 2 * m), (0, 0, 0, 0)); ImageDraw.Draw(c).ellipse((0, 0, h + 2 * m - 1, h + 2 * m - 1), fill=PA + (255,))
            mk = Image.new('L', (h, h), 0); ImageDraw.Draw(mk).ellipse((0, 0, h - 1, h - 1), fill=255); c.paste(im, (m, m), mk)
        else:
            w = int(im.width * h / im.height)
            if w > 860: w = 860; im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
            else: im = im.resize((w, h), Image.LANCZOS)
            c = Image.new('RGBA', (im.width + 2 * m, im.height + 2 * m), PA + (255,)); c.paste(im, (m, m))
        sh = Image.new('RGBA', (c.width + 120, c.height + 120), (0, 0, 0, 0)); sh.paste((0, 0, 0, 130), (60, 76), c.getchannel('A'))
        sh = sh.filter(ImageFilter.GaussianBlur(22)); sh.alpha_composite(c, (60, 60)); _pc[k] = sh
    return _pc[k]


def pill(txt, bg=INK, fg=WH, size=40):
    f = font(SANS, size); b = f.getbbox(txt); w = b[2] - b[0] + 70; h = size + 44
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=bg + (255,)); d.text((w / 2, h / 2), txt, font=f, fill=fg, anchor='mm'); return im


def script(txt, col, size=110): return TL_(txt, GV, size, col)


def notes_bg(b, t, col=NOTE, n=18, seed=7):
    """全片背景：音符慢慢往上飄。"""
    r = random.Random(seed); lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(n):
        x = r.random() * W + math.sin(t * .8 + k) * 14; sp = 18 + r.random() * 34
        y = (r.random() * H * 1.2 - t * sp) % (H + 120) - 60; s = int(34 + r.random() * 30)
        d.text((x, y), '♪♫'[k % 2], font=font(SYM, s), fill=col + (60,), anchor='mm')
    b.alpha_composite(lay)


def bg(col, t, nc=NOTE):
    b = solid(col); notes_bg(b, t, nc); return b


def circle_draw(b, cx, cy, rx, ry, p, col=RED, w=10):
    if p <= 0: return
    d = ImageDraw.Draw(b); n = int(80 * p)
    pts = [(cx + rx * math.cos(-1.9 + 6.6 * k / 80) * (1 + .04 * math.sin(k * .4)), cy + ry * math.sin(-1.9 + 6.6 * k / 80)) for k in range(n + 1)]
    if len(pts) > 1: d.line(pts, fill=col, width=w, joint='curve')


def strike(b, x0, y0, x1, y1, p, col=RED, w=22):
    if p <= 0: return
    ImageDraw.Draw(b).line((x0, y0, x0 + (x1 - x0) * p, y0 + (y1 - y0) * p), fill=col, width=w)


def arrow(b, x0, y, x1, p, col=WH, w=14):
    if p <= 0: return
    d = ImageDraw.Draw(b); xe = lerp(x0, x1, p); d.line((x0, y, xe, y), fill=col, width=w)
    if p >= 1: d.polygon([(x1, y - 30), (x1 + 40, y), (x1, y + 30)], fill=col)


# ---------- 示意圖 ----------
def trumpet_icon(open_=1.0, col=GOLD, plunger=True, scale=1.0):
    """小號側面示意＋喇叭口前的吸盤（open_=0 蓋住、1 打開）。"""
    s = scale; im = Image.new('RGBA', (int(900 * s), int(520 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def P(x, y): return (x * s, y * s)
    d.rounded_rectangle((*P(40, 236), *P(520, 264)), int(12 * s), fill=col + (255,))          # 管身
    d.rounded_rectangle((*P(160, 296), *P(470, 322)), int(10 * s), fill=col + (255,))
    for x in (250, 310, 370):                                                                     # 活塞
        d.rounded_rectangle((*P(x - 16, 180), *P(x + 16, 300)), int(8 * s), fill=col + (255,)); d.ellipse((*P(x - 22, 164), *P(x + 22, 188)), fill=CR + (255,))
    d.rectangle((*P(14, 240), *P(44, 260)), fill=CR + (255,))                                    # 吹嘴
    d.polygon([P(520, 236), P(700, 140), P(700, 360), P(520, 264)], fill=col + (255,))          # 喇叭口
    d.ellipse((*P(680, 140), *P(720, 360)), fill=(200, 140, 40, 255))
    if plunger:
        ang = lerp(0, 55, open_); cx, cy = 760, 250
        cup = Image.new('RGBA', (int(120 * s), int(300 * s)), (0, 0, 0, 0)); dc = ImageDraw.Draw(cup)
        dc.pieslice((0, 0, int(240 * s), int(300 * s)), 90, 270, fill=(150, 40, 30, 255))
        cup = cup.rotate(-ang, Image.BICUBIC, expand=True, center=(0, int(150 * s)))
        im.alpha_composite(cup, (int((cx - 20 - ang * .6) * s), int(cy * s - cup.height / 2)))
    return im


def plunger_icon(handle=1.0, scale=1.0):
    """馬桶吸盤示意：橡膠碗＋木柄（handle=0 木柄拆掉）。"""
    s = scale; im = Image.new('RGBA', (int(360 * s), int(560 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if handle > 0:
        y0 = lerp(-240, 20, handle)
        d.rounded_rectangle((150 * s, y0 * s, 210 * s, (y0 + 330) * s), int(20 * s), fill=(176, 120, 64, int(255 * min(1, handle * 2))))
    d.chord((20 * s, 300 * s, 340 * s, 620 * s), 180, 360, fill=(150, 40, 30, 255))
    d.rectangle((20 * s, 455 * s, 340 * s, 470 * s), fill=(120, 30, 22, 255))
    return im


def wave_icon(t, mode, p=1.0, col=WH, w=820, h=300):
    """聲音波形：mode 0＝悶住（小、平）、1＝打開（大、有起伏）、可 0~1 漸變。"""
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); n = int(160 * p)
    amp = lerp(.12, .9, mode); pts = []
    for k in range(n):
        x = k / 160 * w; env = .55 + .45 * math.sin(k * .09 + t * 3)
        y = h / 2 + math.sin(k * .55 + t * 14) * h / 2 * amp * env * (.6 + .4 * math.sin(k * .21))
        pts.append((x, y))
    if len(pts) > 1: d.line(pts, fill=col + (255,), width=8, joint='curve')
    return im


def shop_card(title, sub, icon, col=PA, tcol=NV):
    """店面小卡：標題＋小圖示。"""
    c = paper(420, 470, col); im = c.copy(); d = ImageDraw.Draw(im)
    im.alpha_composite(icon, (60 + (420 - icon.width) // 2, 90))
    f = font(BLK, 60); d.text((60 + 210, 60 + 340), title, font=f, fill=tcol, anchor='mm')
    d.text((60 + 210, 60 + 410), sub, font=font(SANS, 30), fill=(110, 100, 90), anchor='mm')
    return im


def credit_line(b, CRED, keys, light):
    if not keys: return
    txt = '照片：' + CRED[keys[-1]] + '｜Wikimedia Commons'
    f = font(SANS, 22)
    while ImageDraw.Draw(b).textlength(txt, font=f) > W - 112 and len(txt) > 20: txt = txt[:-2]
    ImageDraw.Draw(b).text((56, 166), txt, font=f, fill=(40, 30, 22, 210) if light else (235, 225, 205, 210))


def run(g):
    """g＝集數檔的 globals()：需要 SC、T、DUR、CRED、TITLE、LIGHT、LINES。"""
    SC, T, DUR, CRED, TITLE, LIGHT = g['SC'], g['T'], g['DUR'], g['CRED'], g['TITLE'], g['LIGHT']
    R.T = T; R.LINES = g['LINES']

    def chrome(base, light):
        col = (40, 30, 22, 220) if light else (255, 255, 255, 215); d = ImageDraw.Draw(base); f = font(SANS, 28)
        d.text((56, 104), '● ' + TITLE, font=f, fill=col)
        d.text((W - 56 - d.textlength('爵士101', font=f), 104), '爵士101', font=f, fill=col)
        d.line((56, 150, W - 56, 150), fill=col[:3] + (90,), width=2)

    def render(t):
        t = min(t, DUR - .001); i = max(k for k in range(len(T)) if T[k] <= t)
        base, keys = SC[i](t); lt = t - T[i]
        if i > 0 and lt < .4:
            prev, _ = SC[i - 1](T[i] - .001); p = eio(lt / .4); r = int(lerp(0, 1400, p))
            m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).ellipse((540 - r, 960 - r, 540 + r, 960 + r), fill=255)
            prev.paste(base, (0, 0), m); base = prev
        si = min(i, len(R.LINES) - 1)
        chrome(base, LIGHT[i]); R.subtitle(base, si, t, LIGHT[i]); credit_line(base, CRED, keys, LIGHT[i])
        return base.convert('RGB')

    if sys.argv[1] == 'thumbs':
        ts = [float(x) for x in sys.argv[2].split(',')]; ims = [render(x).resize((270, 480)) for x in ts]
        sheet = Image.new('RGB', (270 * 8, 480 * ((len(ims) + 7) // 8)))
        [sheet.paste(im, ((k % 8) * 270, (k // 8) * 480)) for k, im in enumerate(ims)]; sheet.save(sys.argv[3])
    else:
        a, b_, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
        with open(out, 'wb') as f:
            for n in range(a, b_): f.write(render(n / FPS).tobytes())
