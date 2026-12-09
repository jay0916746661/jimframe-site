"""手搖飲的身世 S1 共用：沿用 a01.py 的紙卡、珍珠背景、地圖、杯子，加上 a02／b01 用到的示意圖與通用 render。
新集數：from bt_common import *，寫 SC、T、DUR、CRED、TITLE、LIGHT，最後 run(globals())。"""
import sys, os, math, random, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import a01 as A
from a01 import (R, pcard, pill, script, bg, circle_draw, strike, cup, twmap, draw_tw,
                 BR, CR, TEA, IND, RED, INK, GOLD, PEARL, GV, CI)
from reference_b2_05_render import *
from PIL import Image, ImageDraw, ImageFilter


def _wrap(txt, f, mw, d):
    """字幕換行：數字與英文連在一起不拆（避免 1｜949）。"""
    import re
    toks = re.findall(r'[0-9A-Za-z.,]+|.', txt); out, cur = [], ''
    for tk in toks:
        if d.textlength(cur + tk, font=f) > mw and cur: out.append(cur); cur = tk
        else: cur += tk
    if cur: out.append(cur)
    return out
R.wrap = _wrap


def load_ep(eid):
    p = os.path.join(HERE, '..', '..', 'tools/reel-render/episodes/bubbletea', eid + '_tech.json')
    return json.load(open(p, encoding='utf-8'))


def has_photo(name):
    try:
        Image.open(os.path.join(HERE, 'ph', name + '.jpg')).verify(); return True
    except Exception:
        return False


def map_card(lon, lat, label, w=260):
    """小卡：台灣輪廓＋紅點（示意圖）。"""
    h = int(w * 1.23); card = Image.new('RGBA', (w, h + 90), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 22, fill=PA + (255,))
    pts, Pf = twmap(w // 2, h // 2, int(h * .82)); d.polygon(pts, fill=TEA + (255,))
    x, y = Pf(lon, lat); d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=RED + (255,), outline=WH + (255,), width=4)
    pl = pill(label, RED, WH, 34); card.alpha_composite(pl, ((w - pl.width) // 2, h + 6))
    return card


def foam_cup(p, scale=1.0, seed=2):
    """杯子示意：紅茶＋上層泡沫（p=0~1 泡沫長出來）。"""
    w, h = int(300 * scale), int(460 * scale); im = Image.new('RGBA', (w + 80, h + 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ox, oy = 40, 80
    def xl(y): return ox + (y - oy) / h * w * .14
    def xr(y): return ox + w - (y - oy) / h * w * .14
    d.polygon([(ox, oy), (ox + w, oy), (xr(oy + h), oy + h), (xl(oy + h), oy + h)], fill=(255, 255, 255, 70))
    ty = oy + h * .28
    d.polygon([(xl(ty), ty), (xr(ty), ty), (xr(oy + h), oy + h), (xl(oy + h), oy + h)], fill=(176, 92, 38, 255))
    fh = h * .26 * p; fy = ty - fh
    if p > 0:
        d.polygon([(xl(fy), fy), (xr(fy), fy), (xr(ty + 6), ty + 6), (xl(ty + 6), ty + 6)], fill=(246, 226, 190, 255))
        r = random.Random(seed)
        for k in range(int(90 * p)):
            y = fy + r.random() * max(1, fh); x = xl(y) + 8 + r.random() * (xr(y) - xl(y) - 16); s = 3 + r.random() * 9 * scale
            d.ellipse((x - s, y - s, x + s, y + s), outline=(200, 160, 110, 255), width=2)
        for k in range(int(10 * p)):  # 冒出杯口的小泡
            x = ox + 30 + r.random() * (w - 60); y = fy - r.random() * 40 * p; s = 4 + r.random() * 8
            d.ellipse((x - s, y - s, x + s, y + s), fill=(250, 236, 205, 230))
    d.polygon([(ox, oy), (ox + w, oy), (xr(oy + h), oy + h), (xl(oy + h), oy + h)], outline=(255, 255, 255, 230), width=int(7 * scale))
    return im


def shaker_icon(col=INK, scale=1.0):
    """雪克杯示意：上蓋＋杯身。"""
    w, h = int(150 * scale), int(330 * scale); im = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((10 + w * .3, 10, 10 + w * .7, 10 + h * .14), 10, fill=col + (255,))
    d.polygon([(10 + w * .12, 10 + h * .16), (10 + w * .88, 10 + h * .16), (10 + w * .95, 10 + h * .34), (10 + w * .05, 10 + h * .34)], fill=col + (255,))
    d.polygon([(10 + w * .05, 10 + h * .36), (10 + w * .95, 10 + h * .36), (10 + w * .82, 10 + h), (10 + w * .18, 10 + h)], fill=col + (255,))
    d.line((10 + w * .2, 10 + h * .5, 10 + w * .26, 10 + h * .9), fill=(255, 255, 255, 120), width=int(8 * scale))
    return im


def machine_icon(t, col=INK):
    """搖茶機示意：機台＋上面兩個杯子左右晃。"""
    im = Image.new('RGBA', (360, 380), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 230, 340, 370), 24, fill=col + (255,))
    d.ellipse((60, 280, 100, 320), fill=(240, 179, 90, 255)); d.rounded_rectangle((130, 285, 300, 315), 10, fill=(255, 255, 255, 80))
    sh = math.sin(t * 40) * 14
    for cx in (110, 250):
        x = cx + sh
        d.polygon([(x - 45, 70), (x + 45, 70), (x + 36, 220), (x - 36, 220)], fill=(214, 170, 120, 255), outline=(255, 255, 255, 230))
        d.rounded_rectangle((x - 52, 56, x + 52, 74), 6, fill=(255, 255, 255, 235))
    return im


def stall_icon(p=1.0, col=(150, 96, 52)):
    """路邊攤示意：木頭攤車，p 從 0 到 1 一塊一塊組起來。"""
    im = Image.new('RGBA', (520, 460), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    parts = [
        lambda: d.rectangle((60, 250, 460, 380), fill=col + (255,)),                   # 櫃身
        lambda: [d.line((60, 250 + k * 32, 460, 250 + k * 32), fill=(110, 68, 34, 255), width=4) for k in range(1, 4)],
        lambda: d.ellipse((100, 370, 170, 440), fill=INK + (255,)),                       # 輪子
        lambda: d.ellipse((350, 370, 420, 440), fill=INK + (255,)),
        lambda: (d.line((80, 250, 80, 90), fill=col + (255,), width=16), d.line((440, 250, 440, 90), fill=col + (255,), width=16)),
        lambda: [d.polygon([(40 + k * 88, 60), (128 + k * 88, 60), (128 + k * 88, 120), (40 + k * 88, 120)],
                           fill=(RED if k % 2 == 0 else CR) + (255,)) for k in range(5)],  # 條紋遮陽棚
        lambda: [d.rectangle((120 + k * 70, 205, 160 + k * 70, 250), fill=(214, 170, 120, 255)) for k in range(5)],  # 杯子
    ]
    for k, f in enumerate(parts):
        if p * len(parts) > k: f()
    return im


def magazine_icon():
    im = Image.new('RGBA', (420, 540), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, 419, 539), 14, fill=(250, 246, 238, 255), outline=INK + (255,), width=5)
    d.rectangle((30, 30, 390, 210), fill=(200, 120, 58, 255))
    for k in range(9):
        d.line((30, 250 + k * 30, 390 - (k % 3) * 60, 250 + k * 30), fill=(120, 110, 100, 255), width=8)
    return im


def bar_chart(p, base_h=220, mult=2.0):
    """同業 vs 50嵐 價格高度對照（示意，只畫『貴一倍』）。"""
    im = Image.new('RGBA', (600, 620), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.line((40, 560, 560, 560), fill=INK + (255,), width=6)
    h1 = base_h * eo(pr(p, 0, .4)); h2 = base_h * mult * eo(pr(p, .35, .9))
    d.rounded_rectangle((90, 560 - h1, 250, 560), 12, fill=(140, 130, 120, 255))
    d.rounded_rectangle((350, 560 - h2, 510, 560), 12, fill=RED + (255,))
    return im


def credit_line(b, CRED, keys, light):
    if not keys: return
    txt = '照片：' + CRED[keys[-1]] + '｜Wikimedia Commons'
    f = font(SANS, 22)
    while ImageDraw.Draw(b).textlength(txt, font=f) > W - 112 and len(txt) > 20: txt = txt[:-2]
    ImageDraw.Draw(b).text((56, 166), txt, font=f, fill=(40, 30, 22, 210) if light else (235, 225, 205, 210))


def num_roll(b, v0, v1, p, x, y, col, size=170, suffix=''):
    v = int(lerp(v0, v1, eo(p))); s = f'{v:,}' + suffix
    place(b, TL_(s, SER, size, col), x, y, 1, 0, min(1, p * 4))


def run(g):
    """g = 集數檔的 globals()：需要 SC、T、DUR、CRED、TITLE、LIGHT、ep。"""
    SC, T, DUR, CRED, TITLE, LIGHT = g['SC'], g['T'], g['DUR'], g['CRED'], g['TITLE'], g['LIGHT']
    R.T = T; R.LINES = [(l['zh'], l['en'], l['hl']) for l in g['ep']['lines']]

    def chrome(base, light):
        col = (40, 30, 22, 220) if light else (255, 255, 255, 215); d = ImageDraw.Draw(base); f = font(SANS, 28)
        d.text((56, 104), '● ' + TITLE, font=f, fill=col)
        d.text((W - 56 - d.textlength('手搖飲的身世', font=f), 104), '手搖飲的身世', font=f, fill=col)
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
