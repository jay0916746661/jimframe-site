"""bt_a02 泡沫紅茶｜為什麼要搖 — S1 紙卡版（2026-12-09）
出處：Taipei Times 2018/11/13（1980 年代、紅茶加糖水、加冰搖、泡沫、先手搖後機器）
      食尚玩家 supertaste.tvbs.com.tw/food/338793（雙全紅茶自稱 1949；台中中國醫藥大學附近茶行；至今沒有確切證據）"""
from bt_common import *

ep = load_ep('bt_a02')
TITLE = '泡沫紅茶｜為什麼要搖'
T = [0.0, 2.5, 8.05, 10.75, 13.9, 19.15, 25.5, 28.15]; DUR = 31.766
LIGHT = [False, True, False, False, True, False, False, False]
CRED = {'a02_top': 'Nandaro｜Variations of Taiwanese tapioca pearls｜CC BY-SA 3.0',
        'tealeaf': 'Patrick Kolencherry｜Ceylon black tea leaves｜CC BY-SA 3.0',
        'ice': 'Nattu｜Ice cubes in a glass｜CC BY 2.0',
        'shaker': 'SKopp｜Cocktail shaker, open｜CC BY 4.0',
        'cmu': 'Cbliu｜CMU Yingcai Campus（中國醫藥大學）｜CC BY-SA 4.0'}


def s0(t):  # 手搖飲，為什麼要「搖」？
    lt = t; b = bg(BR, t); disc(b, 540, 760, int(470 * back(pr(lt, 0, .45))), (98, 64, 44))
    place(b, pcard('a02_top', 420), lerp(-500, 330, back(pr(lt, .15, .6))), 860, 1, -7)
    sh = math.sin(lt * 34) * 18 * (1 if lt > .8 else 0)
    place(b, shaker_icon(CR, 1.1), 790, 820, back(pr(lt, .7, 1.1)), sh)
    place(b, TL_('搖', BLK, 300, GOLD, 8, INK), 540 + sh * .6, 430, back(pr(lt, .3, .7)), -sh * .3)
    reveal(b, script('Why shake it?', CR, 110), 540, 1250, eio(pr(lt, 1.2, 2.3)))
    return b, (['a02_top'] if lt > .15 else [])


def s1(t):  # 1980 年代，紅茶＋糖水＋冰塊，用力搖
    lt = t - T[1]; b = bg(CR, t, (150, 110, 80)); disc(b, 540, 800, int(lerp(0, 520, eo(pr(lt, 0, .5)))), (226, 205, 170))
    yr = int(lerp(1950, 1980, eo(pr(lt, .1, 1.1)))); place(b, TL_(f'{yr}s' if lt > 1.1 else str(yr), SER, 170, BR), 540, 300, 1, 0, eo(pr(lt, .05, .25)))
    keys = []
    if lt > .9:
        place(b, pcard('tealeaf', 260), lerp(-400, 250, back(pr(lt, .9, 1.4))), 640, 1, -6); keys.append('tealeaf')
        place(b, pill('紅茶', BR), 250, 800, back(pr(lt, 1.3, 1.7)), -6)
    if lt > 1.9:
        place(b, pill('＋ 糖水', TEA, WH, 46), 540, 470, back(pr(lt, 1.9, 2.3)))
    if lt > 2.5:
        place(b, pcard('ice', 260), lerp(1500, 830, back(pr(lt, 2.5, 3.0))), 640, 1, 6); keys.append('ice')
        place(b, pill('冰塊', IND), 830, 800, back(pr(lt, 2.9, 3.3)), 6)
    if lt > 3.5:
        wob = math.sin(lt * 38) * 12 * (1 if lt > 4.1 else 0)
        place(b, pcard('shaker', 380), 540, lerp(-500, 1060, back(pr(lt, 3.5, 4.0))), 1, wob); keys.append('shaker')
        reveal(b, script('shake it hard', RED, 78), 540, 1300, eio(pr(lt, 4.2, 5.2)))
    return b, keys


def s2(t):  # 搖完，杯口浮起一大層泡沫
    lt = t - T[2]; b = bg(IND, t, (10, 14, 40)); disc(b, 540, 820, int(lerp(0, 520, eo(pr(lt, 0, .45)))), (48, 58, 112))
    place(b, foam_cup(eo(pr(lt, .3, 1.6)), 1.3), 540, 860, back(pr(lt, 0, .4)))
    circle_draw(b, 540, 600, 260, 110, eio(pr(lt, 1.5, 2.1)), GOLD)
    place(b, pill('泡沫', RED, WH, 52), 860, 470, back(pr(lt, 1.7, 2.1)), 8)
    reveal(b, script('a head of foam', GOLD, 92), 540, 1300, eio(pr(lt, 1.4, 2.4)))
    return b, []


def s3(t):  # 一開始用手搖，後來才改用機器
    lt = t - T[3]; b = bg(RED, t, (90, 10, 8)); disc(b, 540, 800, int(lerp(0, 500, eo(pr(lt, 0, .4)))), (130, 26, 18))
    x1 = lerp(-400, 290, back(pr(lt, 0, .5))); place(b, paper(400, 520), x1, 780, 1, -5)
    place(b, shaker_icon(BR, .9), x1, 730, 1, math.sin(lt * 30) * 16 - 5); place(b, TL_('手搖', BLK, 72, BR), x1, 960, 1, -5)
    if lt > .9:
        p = eo(pr(lt, .9, 1.3)); d = ImageDraw.Draw(b); d.line((505, 780, lerp(505, 590, p), 780), fill=WH, width=14)
        if p >= 1: d.polygon([(590, 750), (630, 780), (590, 810)], fill=WH)
    if lt > 1.2:
        x2 = lerp(1500, 800, back(pr(lt, 1.2, 1.7))); place(b, paper(400, 520), x2, 780, 1, 5)
        place(b, machine_icon(lt), x2, 720, .9, 5); place(b, TL_('機器', BLK, 72, BR), x2, 960, 1, 5)
    reveal(b, script('by hand, then machine', CR, 74), 540, 1270, eio(pr(lt, 1.8, 2.9)))
    return b, []


def s4(t):  # 第一家是誰？台南雙全紅茶說 1949
    lt = t - T[4]; b = bg(CR, t, (150, 110, 80)); disc(b, 540, 820, int(lerp(0, 520, eo(pr(lt, 0, .5)))), (226, 205, 170))
    sh = math.sin(lt * 60) * 14 * max(0, 1 - pr(lt, .4, .8))
    place(b, TL_('第一家？', BLK, 130, BR, 0), 540 + sh, 330, back(pr(lt, 0, .35)), 0, 1 - eo(pr(lt, 1.0, 1.3)))
    if lt > 1.1:
        yr = int(lerp(1900, 1949, eo(pr(lt, 1.1, 2.4)))); place(b, TL_(str(yr), SER, 200, BR), 540, 330, 1, 0, eo(pr(lt, 1.1, 1.3)))
        place(b, TL_('台南・雙全紅茶的說法', SANS, 42, TEA), 540, 460, 1, 0, eo(pr(lt, 1.5, 1.9)))
    if lt > 2.3:
        place(b, map_card(120.21, 22.99, '台南', 300), lerp(-400, 330, back(pr(lt, 2.3, 2.8))), 860, 1, -5)
    if lt > 2.9:
        x = lerp(1500, 760, back(pr(lt, 2.9, 3.4))); place(b, paper(400, 300), x, 840, 1, 5)
        place(b, TL_('店家自己說', BLK, 58, BR), x, 800, 1, 5); place(b, TL_('1949', SER, 90, RED), x, 900, 1, 5)
    reveal(b, script('claimed since 1949', RED, 80), 540, 1290, eio(pr(lt, 3.8, 4.9)))
    return b, []


def s5(t):  # 台中：中國醫藥大學附近的茶行，改賣給學生
    lt = t - T[5]; b = bg(IND, t, (10, 14, 40)); disc(b, 540, 820, int(lerp(0, 520, eo(pr(lt, 0, .5)))), (48, 58, 112))
    place(b, TL_('台中的說法', BLK, 100, CR), 540, 300, back(pr(lt, 0, .4)))
    keys = []
    if lt < 3.6:
        a = pr(lt, 2.0, 2.6)
        place(b, pcard('cmu', 440), lerp(lerp(-600, 540, back(pr(lt, .2, .7))), 340, eio(a)), lerp(760, 680, eio(a)), lerp(1, .7, eio(a)), lerp(3, -6, a)); keys.append('cmu')
        place(b, pill('中國醫藥大學附近', TEA, WH, 40), 540, 1030, back(pr(lt, .8, 1.2)) * (1 - eio(a)))
        if lt > 2.0:
            place(b, map_card(120.68, 24.15, '台中', 250), lerp(1500, 800, back(pr(lt, 2.0, 2.5))), 700, 1, 6)
            place(b, pill('茶行 → 改賣泡沫紅茶給學生', RED, WH, 40), 540, 1080, back(pr(lt, 2.5, 2.9)))
    else:  # A vs B
        for k, (nm, sub, x, rt) in enumerate([('台南', '1949', 300, -6), ('台中', '中醫大旁茶行', 780, 6)]):
            xx = lerp(-400 if k == 0 else 1500, x, back(pr(lt, 3.6 + k * .3, 4.1 + k * .3)))
            place(b, paper(420, 340), xx, 780, 1, rt); place(b, TL_(nm, BLK, 100, BR), xx, 730, 1, rt)
            place(b, TL_(sub, SER if k == 0 else BLK, 80 if k == 0 else 48, TEA), xx, 850, 1, rt)
        place(b, TL_('VS', BLK, 110, WH, 5, INK), 540, 790, back(pr(lt, 4.4, 4.8)))
        reveal(b, script('two stories', GOLD, 100), 540, 1260, eio(pr(lt, 4.8, 5.9)))
    return b, keys


def s6(t):  # 到現在，兩邊都沒有確切證據
    lt = t - T[6]; b = bg(INK, t, (60, 40, 30)); disc(b, 540, 800, int(lerp(0, 500, eo(pr(lt, 0, .4)))), (40, 40, 48))
    for k, (nm, x, rt) in enumerate([('台南', 320, -6), ('台中', 760, 6)]):
        place(b, paper(380, 300), x, lerp(-400, 760, back(pr(lt, k * .2, k * .2 + .45))), 1, rt)
        place(b, TL_(nm, BLK, 100, BR), x, lerp(-400, 760, back(pr(lt, k * .2, k * .2 + .45))), 1, rt)
    sh = math.sin(lt * 80) * 16 * max(0, 1 - pr(lt, 1.2, 1.6)) if lt > .9 else 0
    stamp(b, 540 + sh, 1040, '沒有定論', pr(lt, .9, 1.2), RED, 230)
    reveal(b, script('still unsettled', GOLD, 96), 540, 1270, eio(pr(lt, 1.4, 2.4)))
    return b, []


def s7(t):  # 你覺得起源在哪？留言選一個
    lt = t - T[7]; b = bg((120, 70, 36), t); sw = math.sin(lt * 2.2) * 5
    place(b, map_card(120.21, 22.99, '台南', 320), 300, lerp(-500, 720, back(pr(lt, 0, .5))), 1, -8 + sw)
    place(b, map_card(120.68, 24.15, '台中', 320), 780, lerp(-500, 720, back(pr(lt, .2, .7))), 1, 8 - sw)
    place(b, TL_('VS', BLK, 120, WH, 6, INK), 540, 700, 1 + .1 * math.sin(lt * 8), 0, eo(pr(lt, .6, .9)))
    place(b, pill('留言選一個', INK, WH, 52), 540, 1130, back(pr(lt, 1.0, 1.4)))
    place(b, TL_('@bubbletea.origins', SANS, 46, WH), 540, 1260, 1, 0, eo(pr(lt, 1.8, 2.2)))
    return b, []


SC = [s0, s1, s2, s3, s4, s5, s6, s7]
if __name__ == '__main__':
    run(globals())
