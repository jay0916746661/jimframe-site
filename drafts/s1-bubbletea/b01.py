"""bt_b01 50嵐｜從路邊攤開始 — S1 紙卡版（2026-12-09）
出處：數位時代 bnext.com.tw/article/93357（1994 台南小攤；馬紹維與妹妹馬雅芬集資 1 萬元；母親雞排攤旁、父親做攤子；
      店名取自雜誌上的日本姓氏五十嵐；茶葉現泡不用茶粉、一度比同業貴一倍；2002 年中區第一家比當地貴 5 元；全台逾 600 家）"""
from bt_common import *

ep = load_ep('bt_b01')
TITLE = '50嵐｜從路邊攤開始'
T = [0.0, 3.7, 8.45, 13.0, 17.25, 22.2, 26.6, 29.6]; DUR = 32.566
LIGHT = [False, True, False, False, True, False, False, False]
CRED = {'b01_tainan': 'Mint2005｜50Lan Tainan Dexing Store, 2024｜CC BY-SA 4.0',
        'chicken': 'Cho Hsun Lu｜Taiwan Style Fried Chicken Stall｜CC BY 3.0',
        'tealeaf': 'Patrick Kolencherry｜Ceylon black tea leaves｜CC BY-SA 3.0',
        'b01_tc': 'Saimmx｜50-Lan Yizhong Store, 2025｜CC0',
        'b01_queue': '玄史生｜People waiting in front of 50 Lan Minsheng Store｜CC0',
        'tc2014': 'Rory Finneren｜50 Lan Bubble Tea in Taichung｜CC BY 2.0'}


def s0(t):  # 一開始只是台南路邊的一個小攤
    lt = t; b = bg(BR, t); disc(b, 540, 760, int(470 * back(pr(lt, 0, .45))), (98, 64, 44))
    place(b, pcard('b01_tainan', 400), lerp(-600, 420, back(pr(lt, .1, .6))), 640, 1, -5)
    place(b, map_card(120.21, 22.99, '台南', 230), lerp(1500, 860, back(pr(lt, 1.0, 1.5))), 560, 1, 7)
    place(b, stall_icon(eo(pr(lt, 1.6, 2.6))), 560, 1030, .75)
    reveal(b, script('a street stall', CR, 100), 540, 1290, eio(pr(lt, 2.3, 3.4)))
    return b, ['b01_tainan']


def s1(t):  # 1994，兄妹湊 1 萬元
    lt = t - T[1]; b = bg(CR, t, (150, 110, 80)); disc(b, 540, 820, int(lerp(0, 520, eo(pr(lt, 0, .5)))), (226, 205, 170))
    yr = int(lerp(1960, 1994, eo(pr(lt, .1, 1.2)))); place(b, TL_(str(yr), SER, 190, BR), 540, 320, 1, 0, eo(pr(lt, .05, .25)))
    for k, (top, nm, x, rt) in enumerate([('哥哥', '馬紹維', 300, -6), ('妹妹', '馬雅芬', 780, 6)]):
        xx = lerp(-400 if k == 0 else 1500, x, back(pr(lt, 1.0 + k * .35, 1.5 + k * .35)))
        place(b, paper(380, 260), xx, 640, 1, rt); place(b, TL_(top, SANS, 44, TEA), xx, 590, 1, rt); place(b, TL_(nm, BLK, 84, BR), xx, 680, 1, rt)
    if lt > 2.3:
        place(b, TL_('＋', BLK, 120, RED), 540, 640, back(pr(lt, 2.0, 2.3)))
        num_roll(b, 0, 10000, pr(lt, 2.4, 3.6), 540, 980, RED, 190)
        place(b, pill('元・開店資金', INK, WH, 44), 540, 1130, back(pr(lt, 3.5, 3.9)))
    return b, []


def s2(t):  # 攤子擺在媽媽的雞排攤旁邊，木工是爸爸幫忙做的
    lt = t - T[2]; b = bg(IND, t, (10, 14, 40)); disc(b, 540, 820, int(lerp(0, 520, eo(pr(lt, 0, .5)))), (48, 58, 112))
    keys = []
    a = pr(lt, 2.0, 2.6)
    place(b, pcard('chicken', 380), lerp(lerp(-600, 540, back(pr(lt, .1, .6))), 300, eio(a)), lerp(620, 560, eio(a)), lerp(1, .72, eio(a)), lerp(-3, -7, a)); keys.append('chicken')
    place(b, pill('媽媽的雞排攤', RED, WH, 44), lerp(540, 300, eio(a)), lerp(880, 760, eio(a)), back(pr(lt, .7, 1.1)), -4)
    if lt > 2.2:
        place(b, stall_icon(eo(pr(lt, 2.3, 3.8))), 760, 640, .72)
        if lt > 2.3: place(b, TL_('旁邊', BLK, 60, GOLD), 600, 430, back(pr(lt, 2.3, 2.7)), -4)
        place(b, pill('爸爸做的攤子', TEA, WH, 44), 760, 900, back(pr(lt, 3.3, 3.7)), 4)
    reveal(b, script('a family stall', GOLD, 100), 540, 1260, eio(pr(lt, 3.2, 4.3)))
    return b, keys


def s3(t):  # 店名：雜誌上的日本姓氏「五十嵐」
    lt = t - T[3]; b = bg(RED, t, (90, 10, 8)); disc(b, 540, 820, int(lerp(0, 520, eo(pr(lt, 0, .4)))), (130, 26, 18))
    flip = eo(pr(lt, 0, .5)); mg = magazine_icon(); place(b, mg.resize((max(1, int(mg.width * flip)), mg.height)), 300, 700, .8, -6)
    place(b, pill('雜誌', INK, WH, 40), 300, 960, back(pr(lt, .4, .8)), -6)
    x = 760; place(b, paper(380, 420), x, 700, back(pr(lt, .8, 1.3)), 5)
    for k, ch in enumerate('五十嵐'):
        place(b, TL_(ch, SER, 120, BR), x, 560 + k * 130, back(pr(lt, 1.2 + k * .3, 1.6 + k * .3)), 5)
    circle_draw(b, 760, 690, 220, 250, eio(pr(lt, 2.3, 3.0)), GOLD)
    place(b, pill('日本姓氏', INK, WH, 44), 760, 1000, back(pr(lt, 2.6, 3.0)), 5)
    reveal(b, script('Igarashi', CR, 120), 540, 1240, eio(pr(lt, 2.9, 3.9)))
    return b, []


def s4(t):  # 茶葉現泡、不用茶粉，價格比同業貴一倍
    lt = t - T[4]; b = bg(CR, t, (150, 110, 80)); disc(b, 540, 820, int(lerp(0, 520, eo(pr(lt, 0, .5)))), (226, 205, 170))
    keys = []
    if lt < 2.4:
        place(b, pcard('tealeaf', 300), lerp(-500, 310, back(pr(lt, .1, .6))), 620, 1, -6); keys.append('tealeaf')
        place(b, pill('茶葉現泡', BR), 310, 820, back(pr(lt, .5, .9)), -6)
        x = lerp(1500, 780, back(pr(lt, .9, 1.4))); place(b, paper(340, 300), x, 640, 1, 6); place(b, TL_('茶粉', BLK, 100, (140, 130, 120)), x, 640, 1, 6)
        strike(b, x - 140, 520, x + 140, 760, eio(pr(lt, 1.4, 1.7))); strike(b, x + 140, 520, x - 140, 760, eio(pr(lt, 1.6, 1.9)))
    else:
        place(b, bar_chart(pr(lt, 2.4, 3.6)), 540, 720, back(pr(lt, 2.4, 2.7)))
        place(b, pill('同業', INK, WH, 40), 410, 1090, back(pr(lt, 2.6, 2.9))); place(b, pill('50嵐', RED, WH, 40), 670, 1090, back(pr(lt, 3.0, 3.3)))
        sh = math.sin(lt * 80) * 14 * max(0, 1 - pr(lt, 3.9, 4.3)) if lt > 3.6 else 0
        stamp(b, 760 + sh, 420, '貴一倍', pr(lt, 3.6, 3.9), RED, 200)
    reveal(b, script('twice the price', RED, 80), 540, 1260, eio(pr(lt, 3.6, 4.7)))
    return b, keys


def s5(t):  # 2002 年到台中，還是比當地貴 5 元
    lt = t - T[5]; b = bg(IND, t, (10, 14, 40)); disc(b, 540, 820, int(lerp(0, 520, eo(pr(lt, 0, .5)))), (48, 58, 112))
    yr = int(lerp(1994, 2002, eo(pr(lt, .1, 1.0)))); place(b, TL_(str(yr), SER, 190, GOLD), 540, 320, 1, 0, eo(pr(lt, .05, .25)))
    place(b, pcard('b01_tc', 470), lerp(-500, 330, back(pr(lt, .4, .9))), 760, 1, -5)
    place(b, map_card(120.68, 24.15, '台中', 240), lerp(1500, 810, back(pr(lt, 1.2, 1.7))), 640, 1, 6)
    place(b, TL_('+5', SER, 170, RED, 6, WH), 810, 980, back(pr(lt, 2.6, 3.0)), 6)
    place(b, pill('元・比當地貴', INK, WH, 40), 810, 1110, back(pr(lt, 2.9, 3.3)), 6)
    return b, ['b01_tc']


def s6(t):  # 現在，全台超過 600 家門市
    lt = t - T[6]; b = bg(BR, t)
    place(b, pcard('b01_queue', 340), lerp(-500, 300, back(pr(lt, 0, .5))), 560, 1, -6)
    P = draw_tw(b, 760, 820, lerp(300, 640, eo(pr(lt, .2, .8))), TEA, 1.0, CR)
    r = random.Random(7); pts, _ = twmap(760, 820, 640)
    from matplotlib.path import Path as MP
    path = MP(pts); d = ImageDraw.Draw(b); n = 0
    for k in range(3000):
        x = 600 + r.random() * 320; y = 470 + r.random() * 700
        if not path.contains_point((x, y)): continue
        n += 1; q = pr(lt, .8 + n / 150 * 1.6, 1.0 + n / 150 * 1.6)
        if q > 0: s = 8 * back(q); d.ellipse((x - s, y - s, x + s, y + s), fill=[RED, WH, PEARL][n % 3])
        if n >= 150: break
    place(b, TL_('超過', BLK, 56, CR), 300, 900, eo(pr(lt, .9, 1.2)))
    num_roll(b, 0, 600, pr(lt, .9, 2.2), 300, 1030, GOLD, 170)
    place(b, pill('家門市', INK, WH, 44), 300, 1160, back(pr(lt, 2.0, 2.4)))
    return b, ['b01_queue']


def s7(t):  # 你在 50嵐都點什麼？
    lt = t - T[7]; b = bg((120, 70, 36), t); sw = math.sin(lt * 2.2) * 5
    place(b, pcard('tc2014', 560), 540, lerp(-600, 720, back(pr(lt, 0, .5))), 1, -3 + sw)
    for k, (tx, x) in enumerate([('純茶', 330), ('奶茶', 750)]):
        place(b, pill(tx, INK, WH, 56), x, 1120, back(pr(lt, .7 + k * .3, 1.1 + k * .3)), sw)
    place(b, TL_('@bubbletea.origins', SANS, 46, WH), 540, 1260, 1, 0, eo(pr(lt, 1.6, 2.0)))
    return b, ['tc2014']


SC = [s0, s1, s2, s3, s4, s5, s6, s7]
if __name__ == '__main__':
    run(globals())
