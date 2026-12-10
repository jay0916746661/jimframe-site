"""art101 mh32 霍爾班《大使》— S2 拼貼雜誌風（2026-12-09 第一次試做）
配音沿用 reel-render 成品，T 同 S1 版（v3 silencedetect）。12 fps 逐格。"""
from collage_common import *

ep = json.load(open(os.path.join(HERE, '..', '..', 'tools/reel-render/episodes/art101/art101_mh32.json'), encoding='utf-8'))
SERIES = 'ART101 · THE AMBASSADORS'
T = [0.0, 6.55, 9.75, 15.25, 22.3, 27.95, 32.7, 36.5, 40.6]; DUR = 46.0
# (英文勒索信大標, 中文副標, 亂數種子, 藍底字母位置)
HEAD = [('LOOK SIDEWAYS', '斜著看，才看得到', 3, 5), ('HOLBEIN 1533', '霍爾班《大使》', 8, 8),
        ('TWO FRIENDS', '大使與主教', 11, 0), ('TOP SHELF', '當時最頂尖的知識', 14, 4),
        ('ANAMORPHOSIS', '變形透視', 17, 0), ('TOP LEFT', '綠色布簾後面', 21, 4),
        ('JUST A CORNER', '只拉開一角', 23, 7), ('MEMENTO MORI', '提醒你會死', 27, 8), ('WHICH FIRST?', '你會先看哪裡？', 31, 11)]
CRED = {'full': 'Hans Holbein the Younger｜The Ambassadors (1533)｜公有領域｜Wikimedia Commons',
        'blob': 'Hans Holbein the Younger｜The Ambassadors（局部）｜公有領域｜Wikimedia Commons',
        'self': 'Hans Holbein the Younger｜Self-Portrait（Uffizi）｜公有領域｜Wikimedia Commons',
        'lute': 'Hans Holbein the Younger｜The Ambassadors, detail of globe, lute, and books｜公有領域｜Wikimedia Commons',
        'skull': '《大使》局部以程式斜角壓回還原（示意）',
        'cross': 'Hans Holbein the Younger｜The Ambassadors（左上角局部）｜公有領域｜Wikimedia Commons',
        'ng': 'Ray in Manila｜The National Gallery, Trafalgar Square, London｜CC BY 2.0｜Wikimedia Commons'}
FACE_L = (560, 300, 640, 640); FACE_R = (3000, 380, 600, 600); SHELF = (1480, 640, 480, 480)
GLOBE2 = (1540, 2060, 420, 420); BOOK = (2040, 2360, 700, 330)


def eye_cut():
    """自己畫的眼睛，剪成紙片（不是照片）。"""
    im = Image.new('RGBA', (240, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(10, 75), (120, 8), (230, 75), (120, 142)], fill=WHITE + (255,), outline=INK + (255,), width=6)
    d.ellipse((82, 37, 158, 113), fill=INK + (255,)); d.ellipse((104, 52, 124, 72), fill=WHITE + (255,))
    return im


def p0(p):
    p.put(1, cutout('blob', 'blob', 860, seed=2), 540, 820, -7, .15, 'blob')
    p.put(2, ransom('?', 220, 40, 0)[0], 860, 520, 8, 1.0)
    p.put(3, eye_cut(), 880, 1220, 16, 1.9)
    p.mark_arrow(830, 1170, 560, 900, 2.5, .6)
    p.put(4, sticker('從右下角\n往上斜著看', font(F_ZHB, 40), 40, YEL, seed=5), 290, 1200, -5, 3.3)
    p.mark_circle(540, 860, 330, 130, 4.4, .6)
    p.scan(110, 560, 970, 1100, 5.0, 1.0)


def p1(p):
    p.put(1, cutout('self', 'self', 430, seed=6), 320, 760, -5, .15, 'self')
    tk = sticker(' ADMIT ONE \n  1533  ', font(F_ARCH, 64), 64, NEWS, seed=7); p.put(2, tk, 780, 560, 7, .9)
    p.put(3, cutout('full_s', 'full', 380, seed=8, tone='col'), 770, 980, 4, 1.6, 'full')
    p.put(4, tape(170, 50, 9), 770, 790, -10, 1.6)
    p.put(5, sticker('The Ambassadors', font(F_MONO, 40), 40, WHITE, seed=10), 560, 1250, -2, 2.2)


def p2(p):
    p.put(1, cutout('full_w', 'full', 460, seed=12), 540, 680, -2, .15, 'full')
    p.put(2, cutout('faceL', 'full', 360, crop=FACE_L, seed=13, circle=True, cell=6), 290, 990, -6, 1.5, 'full')
    p.put(3, sticker('丹特維爾\n法國大使', font(F_ZHB, 40), 40, WHITE, seed=14), 260, 1240, -4, 1.9)
    p.put(4, cutout('faceR', 'full', 360, crop=FACE_R, seed=15, circle=True, cell=6), 790, 990, 5, 2.9, 'full')
    p.put(5, sticker('塞爾夫\n主教', font(F_ZHB, 40), 40, WHITE, seed=16), 810, 1240, 4, 3.3)
    if p.lt > 4.0:
        d = ImageDraw.Draw(p.b); q = pr(p.lt, 4.0, 4.5); n = int(30 * q)
        pts = [(lerp(450, 640, k / 30), 960 - 60 * math.sin(math.pi * k / 30)) for k in range(n + 1)]
        if len(pts) > 1: d.line(pts, fill=BLUE, width=8)
    p.put(6, sticker('friends', font(F_MONO, 42), 42, BLUE, WHITE, seed=17), 540, 860, -3, 4.4)


def p3(p):
    items = [(.3, 'shelf', SHELF, 'full', 300, 640, -5, '天球儀'), (1.6, 'globe2', GLOBE2, 'full', 780, 660, 6, '地球儀'),
             (2.9, 'lute', None, 'lute', 300, 1060, 4, '魯特琴'), (4.1, 'book', BOOK, 'full', 780, 1080, -4, '書')]
    for k, (t0, key, crop, src, x, y, rot, lab) in enumerate(items):
        w = 340 if key != 'book' else 400
        if p.put(10 + k, cutout(key, src, w, crop=crop, seed=20 + k, cell=6), x, y, rot, t0, 'lute' if src == 'lute' else 'full'):
            p.put(20 + k, sticker(lab, font(F_ZHB, 38), 38, YEL if k % 2 == 0 else WHITE, seed=30 + k), x + 40, y + 190, -rot, t0 + .35)
    p.stamp('最頂尖的知識', 540, 870, 5.2, -9)


def p4(p):
    if p.lt < 3.3:
        c = cutout('blob2', 'blob', 860, seed=41)
        # 逐格「壓扁」：2.2 秒起分 4 步，每步一格跳
        st = min(4, int(max(0, p.lt - 2.2) / .25)) if p.lt > 2.2 else 0
        c = c.resize((int(c.width * (1 - .14 * st)), c.height))
        p.put(1, c, 540, 820, -8 - st * 5, .15, 'blob')
        p.put(2, sticker('ana·morph·osis', font(F_MONO, 40), 40, WHITE, seed=42), 540, 520, 3, .8)
        if p.lt > 1.4:
            p.mark_arrow(120, 1220, 380, 1080, 1.4, .4); p.mark_arrow(960, 420, 720, 560, 1.7, .4)
    else:
        p.put(3, cutout('skull', 'skull', 640, seed=43, cell=6), 540, 830, -4, 3.3, 'skull')
        p.mark_circle(540, 820, 340, 300, 3.9, .6)
        p.put(4, sticker('THERE IT IS', font(F_ARCH, 50), 50, BLUE, WHITE, seed=44), 760, 1170, 6, 4.4)


def p5(p):
    p.put(1, cutout('full_c', 'full', 700, seed=51, tone='col'), 600, 860, 2, .15, 'full')
    p.put(2, ransom('?', 200, 52, 0)[0], 900, 470, -6, .5)
    p.mark_arrow(860, 560, 360, 560, 1.1, .6)
    if p.put(3, cutout('crossZ', 'full', 330, crop=(0, 0, 260, 260), seed=53, circle=True, tone='col'), 300, 600, -4, 2.2, 'cross'):
        p.put(4, tape(160, 48, 54), 300, 440, 12, 2.2)
    p.put(5, sticker('十字架', font(F_ZHB, 44), 44, YEL, seed=55), 300, 820, -5, 2.8)


def p6(p):
    p.put(1, cutout('cross', 'cross', 560, seed=61, tone='col'), 420, 830, -3, .15, 'cross')
    # 綠布紙片蓋住十字架，再分三格撕開（逐格）
    st = 0 if p.lt < 1.0 else min(3, 1 + int((p.lt - 1.0) / .3))
    cov = cutout('curtain', 'cross', 300, crop=(300, 0, 600, 1200), seed=62, tone='col')
    p.put(2, cov, 300 + st * 70, 820, 4 + st * 4, .15)
    if st >= 3: p.mark_circle(200, 830, 120, 330, 2.0, .5)
    p.put(3, sticker('只拉開\n一角', font(F_ZH, 64), 64, WHITE, seed=63), 820, 1120, 6, 2.4)


def p7(p):
    p.put(1, cutout('full_m', 'full', 760, seed=71), 540, 820, -2, .15, 'full')
    p.scan(160, 420, 920, 1220, .5, 1.2)
    p.put(2, cutout('skull_s', 'skull', 230, seed=72, circle=True, cell=5, tone='blue'), 820, 1090, 10, 1.0, 'skull')
    p.stamp('你也會死', 480, 1180, 1.6, -10, BLUE, 110)


def p8(p):
    p.put(1, cutout('ng', 'ng', 540, seed=81), 540, 640, -3, .15, 'ng')
    p.put(2, sticker('LONDON · NATIONAL GALLERY', font(F_MONO, 32), 32, NEWS, seed=82), 560, 780, 2, .6)
    p.put(3, sticker('A\n先看兩位大使', font(F_ZH, 50), 50, WHITE, seed=83), 290, 1060, -5, 1.2)
    p.put(4, sticker('B\n先找骷髏', font(F_ZH, 50), 50, YEL, seed=84), 790, 1060, 5, 1.6)
    p.put(5, sticker('留言 A 或 B', font(F_ZHB, 44), 44, BLUE, WHITE, seed=85), 540, 1280, -2, 2.6)


PAGES = [p0, p1, p2, p3, p4, p5, p6, p7, p8]
if __name__ == '__main__':
    run(globals())
