"""六弦101 S1 紙卡版共用（2026-12-09）
沿用 drafts/s1-paper/reference_b2_05_render.py 的紙卡、印章、字幕、轉場；
頻道自己的配色、撥片粒子、吉他示意圖（琴身剪影、琴頭大小、工廠、病歷卡、時間軸、價值長條、地圖卡）。
新集數：from gs_common import *，寫 ep、T、DUR、CRED、TITLE、LIGHT、SC，最後 run(globals())。"""
import sys, os, math, random, json, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 's1-paper'))
import reference_b2_05_render as R
from reference_b2_05_render import *
from PIL import Image, ImageDraw, ImageFilter

_FD = HERE + '/fonts' if os.path.isdir(HERE + '/fonts') else os.path.join(HERE, '..', 's1-bubbletea', 'fonts')
GV = _FD + '/GreatVibes.ttf'; CI = _FD + '/CormorantIt.ttf'
# ── 配色（每句換一個底色）──
WOOD = (59, 36, 24)      # 深木 #3B2418
CR = (239, 228, 204)     # 米白 #EFE4CC
SUN = (217, 119, 43)     # 日落橘 #D9772B（sunburst 外圈）
IND = (27, 37, 86)       # 靛藍 #1B2556
RED = (168, 40, 30)      # 朱紅 #A8281E
INK = (18, 18, 20)       # 墨 #121214
GOLD = (240, 179, 90)    # 金 #F0B35A
PICK = (24, 14, 8)       # 撥片粒子（深色底用淡、淺色底用深）


def _wrap1(txt, f, mw, d):
    toks = re.findall(r'[0-9A-Za-z.,&\'’]+|.', txt); out, cur = [], ''
    for tk in toks:
        if d.textlength(cur + tk, font=f) > mw and cur.strip() and tk not in '，。、；：！？）」』〉》':
            out.append(cur); cur = tk.lstrip()
        else: cur += tk
    if cur: out.append(cur)
    return out


def _wrap(txt, f, mw, d):
    """字幕換行：數字與英文連在一起不拆；標點不放行首；最後一行太短就縮寬重排（避免孤字）。"""
    out = _wrap1(txt, f, mw, d)
    w = mw
    while len(out) > 1 and len(out[-1]) <= 3 and w > mw * .7:
        w -= 40; o2 = _wrap1(txt, f, w, d)
        if len(o2) == len(out): out = o2
    return out
R.wrap = _wrap


def load_ep(n):
    D = json.load(open(f'/home/claude/g3/scripts/ep{n}.json', encoding='utf-8'))
    hl = D.get('hl') or [[] for _ in D['disp']]
    return dict(lines=[dict(zh=z, en=e, hl=h) for z, e, h in zip(D['disp'], D['en'], hl)], D=D)


_pc = {}
def pcard(name, h, m=18):
    k = (name, h)
    if k not in _pc:
        im = Image.open(HERE + '/ph/' + name + '.jpg').convert('RGB'); w = int(im.width * h / im.height); im = im.resize((w, h), Image.LANCZOS)
        c = Image.new('RGBA', (w + 2 * m, h + 2 * m), PA + (255,)); c.paste(im, (m, m))
        sh = Image.new('RGBA', (c.width + 120, c.height + 120), (0, 0, 0, 0)); sh.paste((0, 0, 0, 130), (60, 76), c.getchannel('A'))
        sh = sh.filter(ImageFilter.GaussianBlur(22)); sh.alpha_composite(c, (60, 60)); _pc[k] = sh
    return _pc[k]


def imgcard(im, m=16):
    """任意 RGBA/RGB 圖做成紙卡（地圖卡用）。"""
    im = im.convert('RGB'); c = Image.new('RGBA', (im.width + 2 * m, im.height + 2 * m), PA + (255,)); c.paste(im, (m, m))
    sh = Image.new('RGBA', (c.width + 120, c.height + 120), (0, 0, 0, 0)); sh.paste((0, 0, 0, 130), (60, 76), c.getchannel('A'))
    sh = sh.filter(ImageFilter.GaussianBlur(22)); sh.alpha_composite(c, (60, 60)); return sh


def pill(txt, bg=INK, fg=WH, size=40):
    f = font(SANS, size); b = f.getbbox(txt); w = b[2] - b[0] + 70; h = size + 44
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=bg + (255,)); d.text((w / 2, h / 2), txt, font=f, fill=fg, anchor='mm'); return im


def script(txt, col, size=110): return TL_(txt, GV, size, col)


def _pick_poly(x, y, s, a):
    pts = []
    for k in range(40):  # 撥片：圓角三角形
        th = 2 * math.pi * k / 40; r = s * (1 + .22 * math.cos(3 * th)) * (1.12 if math.sin(th) > .5 else 1)
        pts.append((x + r * math.cos(th + a), y + r * math.sin(th + a)))
    return pts


def picks_bg(b, t, col=PICK, n=18, seed=7, al=60):
    r = random.Random(seed); lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(n):
        x = r.random() * W; sp = 18 + r.random() * 34; y = (r.random() * H * 1.2 - t * sp) % (H + 120) - 60
        s = 14 + r.random() * 16; a = r.random() * 6 + t * (r.random() - .5) * .8
        d.polygon(_pick_poly(x, y, s, a), fill=col + (al,))
    b.alpha_composite(lay)


def bg(col, t, pc=None):
    b = solid(col); light = sum(col) > 500
    picks_bg(b, t, pc or ((120, 90, 60) if light else (255, 236, 205)), al=70 if light else 34); return b


def circle_draw(b, cx, cy, rx, ry, p, col=RED, w=10):
    if p <= 0: return
    d = ImageDraw.Draw(b); n = int(80 * p)
    pts = [(cx + rx * math.cos(-1.9 + 6.6 * k / 80) * (1 + .04 * math.sin(k * .4)), cy + ry * math.sin(-1.9 + 6.6 * k / 80)) for k in range(n + 1)]
    if len(pts) > 1: d.line(pts, fill=col, width=w, joint='curve')


def strike(b, x0, y0, x1, y1, p, col=RED, w=22):
    if p <= 0: return
    ImageDraw.Draw(b).line((x0, y0, x0 + (x1 - x0) * p, y0 + (y1 - y0) * p), fill=col, width=w)


def num_roll(b, v0, v1, p, x, y, col, size=170, suffix='', fmt='{:,}'):
    v = int(lerp(v0, v1, eo(p))); place(b, TL_(fmt.format(v) + suffix, SER, size, col), x, y, 1, 0, min(1, p * 4))


# ── 示意圖 ──
def strat_body(col=SUN, scale=1.0, kind='strat'):
    """琴身剪影（示意）：strat＝雙切角＋大琴頭、tele＝單切角＋小琴頭。"""
    s = scale; im = Image.new('RGBA', (int(300 * s), int(760 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx = 150 * s
    if kind == 'strat':
        body = [(60, 520), (40, 600), (60, 690), (150, 740), (240, 690), (262, 600), (240, 520), (262, 440), (220, 400), (196, 470), (104, 470), (80, 410), (40, 440)]
    else:
        body = [(52, 520), (44, 610), (70, 700), (150, 740), (232, 700), (256, 610), (248, 520), (240, 450), (196, 450), (176, 476), (104, 476), (70, 450), (56, 470)]
    d.polygon([(x * s, y * s) for x, y in body], fill=col + (255,), outline=(255, 255, 255, 230))
    d.polygon([(x * s, y * s) for x, y in [(70, 520), (100, 495), (150, 560), (230, 640), (200, 670), (110, 600)]], fill=(250, 246, 238, 255))  # 護板
    d.rectangle((cx - 16 * s, 120 * s, cx + 16 * s, 520 * s), fill=(214, 170, 110, 255))  # 琴頸
    for k in range(1, 12): d.line((cx - 16 * s, (480 - k * 32) * s, cx + 16 * s, (480 - k * 32) * s), fill=(150, 150, 150, 255), width=max(1, int(2 * s)))
    hw = 70 if kind == 'strat' else 46
    d.rounded_rectangle((cx - 18 * s, 20 * s, cx - 18 * s + hw * s, 124 * s), int(14 * s), fill=(214, 170, 110, 255))  # 琴頭
    for k in range(3): d.rectangle((cx - 4 * s, (560 + k * 36) * s, cx + 46 * s, (574 + k * 36) * s), fill=INK + (255,))  # 拾音器
    return im


def headstock(big=0.0, col=(214, 170, 110)):
    """琴頭大小對照：big 0→1 從小琴頭長成 CBS 大琴頭（示意）。"""
    im = Image.new('RGBA', (300, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    w = lerp(70, 110, big); h = lerp(160, 210, big)
    d.rectangle((120, 230, 160, 420), fill=col + (255,))
    d.rounded_rectangle((116, 230 - h, 116 + w, 236), int(22 + 10 * big), fill=col + (255,), outline=(255, 255, 255, 220), width=4)
    for k in range(6): d.ellipse((116 + w - 26, 230 - h + 20 + k * (h - 40) / 5 - 8, 116 + w - 10, 230 - h + 20 + k * (h - 40) / 5 + 8), fill=(200, 200, 205, 255))
    return im


def factory_icon(col=INK, p=1.0):
    """工廠示意：鋸齒屋頂＋煙囪，p 0→1 從下往上蓋出來。"""
    im = Image.new('RGBA', (440, 320), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    parts = [lambda: d.rectangle((20, 170, 420, 310), fill=col + (255,)),
             lambda: [d.polygon([(20 + k * 100, 170), (120 + k * 100, 170), (120 + k * 100, 100)], fill=col + (255,)) for k in range(4)],
             lambda: d.rectangle((340, 30, 380, 170), fill=col + (255,)),
             lambda: [d.rectangle((50 + k * 90, 210, 100 + k * 90, 250), fill=(240, 179, 90, 255)) for k in range(4)]]
    for k, f in enumerate(parts):
        if p * len(parts) > k: f()
    return im


def med_card(p_cross=1.0, cured=0.0):
    """病歷卡示意：紅十字＋文字線；cured 1 時蓋上綠勾。"""
    im = Image.new('RGBA', (420, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, 419, 519), 22, fill=(250, 246, 238, 255))
    s = 60 * eo(p_cross); cx, cy = 210, 150
    d.rectangle((cx - s, cy - s / 3, cx + s, cy + s / 3), fill=RED + (255,)); d.rectangle((cx - s / 3, cy - s, cx + s / 3, cy + s), fill=RED + (255,))
    for k in range(5): d.line((60, 280 + k * 40, 360 - (k % 2) * 80, 280 + k * 40), fill=(150, 140, 130, 255), width=8)
    if cured > 0:
        q = eo(cured); d.line([(120, 330), (120 + 60 * min(1, q * 2), 330 + 60 * min(1, q * 2))], fill=(40, 150, 80, 255), width=26)
        if q > .5: d.line([(180, 390), (180 + 140 * (q - .5) * 2, 390 - 200 * (q - .5) * 2)], fill=(40, 150, 80, 255), width=26)
    return im


def timeline(b, y, pts, p, col=WH, acc=GOLD, x0=120, x1=960, size=34):
    """時間軸：pts=[(年份字串, 標籤)]，p 0→1 依序點亮。"""
    d = ImageDraw.Draw(b); n = len(pts); d.line((x0, y, x0 + (x1 - x0) * eo(min(1, p * 1.2)), y), fill=col, width=6)
    for k, (yr, lab) in enumerate(pts):
        x = x0 + (x1 - x0) * k / max(1, n - 1); q = pr(p, k / n, k / n + .25)
        if q <= 0: continue
        r = 16 * back(q); d.ellipse((x - r, y - r, x + r, y + r), fill=acc)
        place(b, TL_(yr, SER, size + 10, col), x, y - 52, 1, 0, q)
        place(b, TL_(lab, SANS, size - 4, acc), x, y + 52, 1, 0, q)


def bars(b, cx, cy, items, p, h=360):
    """價值長條：items=[(標籤, 相對高 0~1, 顏色)]。"""
    d = ImageDraw.Draw(b); n = len(items); bw = 170; gap = 90; x0 = cx - (n * bw + (n - 1) * gap) / 2
    d.line((x0 - 30, cy, x0 + n * bw + (n - 1) * gap + 30, cy), fill=INK, width=6)
    for k, (lab, v, c) in enumerate(items):
        q = eo(pr(p, k * .25, k * .25 + .6)); hh = h * v * q; x = x0 + k * (bw + gap)
        d.rounded_rectangle((x, cy - hh, x + bw, cy), 14, fill=c)
        place(b, TL_(lab, BLK, 40, INK), x + bw / 2, cy + 44, 1, 0, q)


def people(b, cx, cy, n, p, col=CR, seed=3):
    """一群人示意（員工＋投資人聚集）。"""
    r = random.Random(seed); d = ImageDraw.Draw(b)
    for k in range(n):
        q = eo(pr(p, k / n * .6, k / n * .6 + .4))
        if q <= 0: continue
        tx = cx + (k % 8 - 3.5) * 70; ty = cy + (k // 8) * 120
        sx = tx + (r.random() - .5) * 900 * (1 - q); sy = ty + (r.random() - .5) * 600 * (1 - q)
        d.ellipse((sx - 20, sy - 64, sx + 20, sy - 24), fill=col); d.rounded_rectangle((sx - 30, sy - 18, sx + 30, sy + 50), 22, fill=col)


def credit_line(b, CRED, keys, light):
    if not keys: return
    au, ti, li = CRED[keys[-1]].split('｜'); f = font(SANS, 22)
    mk = lambda ti: f'照片：{au}｜{ti}｜{li}｜Wikimedia Commons'
    while ImageDraw.Draw(b).textlength(mk(ti), font=f) > W - 112 and len(ti) > 4: ti = ti[:-2].rstrip() + '…' if not ti.endswith('…') else ti[:-2] + '…'
    txt = mk(ti)
    ImageDraw.Draw(b).text((56, 166), txt, font=f, fill=(40, 30, 22, 210) if light else (235, 225, 205, 210))


def run(g):
    SC, T, DUR, CRED, TITLE, LIGHT = g['SC'], g['T'], g['DUR'], g['CRED'], g['TITLE'], g['LIGHT']
    R.T = T; R.LINES = [(l['zh'], l['en'], l['hl']) for l in g['ep']['lines']]

    def chrome(base, light):
        col = (40, 30, 22, 220) if light else (255, 255, 255, 215); d = ImageDraw.Draw(base); f = font(SANS, 28)
        d.text((56, 104), '● ' + TITLE, font=f, fill=col)
        d.text((W - 56 - d.textlength('六弦101', font=f), 104), '六弦101', font=f, fill=col)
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
