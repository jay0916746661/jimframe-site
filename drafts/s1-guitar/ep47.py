"""六弦101 EP47 1965 年以前 — S1 紙卡版（2026-12-09）
出處：en.wikipedia.org/wiki/Fender_(company)（1965 年 1 月以 1300 萬美元賣給 CBS；1965 年琴頭加大）
      en.wikipedia.org/wiki/Leo_Fender（不是吉他手；50 年代鏈球菌鼻竇感染；賣掉後換醫生痊癒；Music Man；1979 G&L）
      reverb.com/news/fender-and-the-cbs-takeover（pre-CBS 較受收藏家青睞；改用聚氨酯漆等量產化變更）
      fender.com/fender-about.html（因健康不佳於 1965 年賣給 CBS）
爭議處理：「比較好」寫成收藏界的看法；CBS 時期變更是逐步發生，用「慢慢」。"""
import sys
sys.path.insert(0, '/home/claude/g3')
from gs_common import *

ep = load_ep(47)
HL = [['1965 年以前'], ['不是吉他手'], ['鏈球菌'], ['1300 萬美元'], ['琴頭變大'], ['pre-CBS'], ['治好了'], ['G&L'], ['pre-CBS']]
for l, h in zip(ep['lines'], HL): l['hl'] = h
TITLE = '1965 年以前'
_tm = json.load(open('/home/claude/g3/out/ep47_s1timing.json'))
T = [0.0] + [s - .15 for s in _tm['starts'][1:]]; DUR = _tm['dur']
LIGHT = [False, True, False, True, True, False, True, False, True]
CRED = {'p47_b': 'Eden, Janine and Jim｜Bob Dylan 的 1964 Stratocaster｜CC BY 2.0',
        'p47_a': 'Mr. Littlehand｜Leo Fender 與早期作品（FGF 博物館）｜CC BY 2.0',
        'p47_e': 'Americasroof｜CBS Building, New York｜CC BY-SA 3.0',
        'p47_c': 'Andrew King｜Fender 等吉他，Bristol Guitar Show 2010｜CC BY-SA 2.0',
        'p47_d': 'Claude-Étienne Armingaud｜G&L Legacy｜CC BY-SA 3.0'}


def s0(t):  # 1965 年以前的 Fender 比較好？關鍵是一筆收購
    lt = t; b = bg(IND, t); disc(b, 540, 760, int(470 * back(pr(lt, 0, .45))), (48, 58, 112))
    num_roll(b, 1950, 1965, pr(lt, .2, 1.1), 540, 320, GOLD, 190, '', '{}')
    place(b, pill('以前', RED, WH, 50), 800, 430, back(pr(lt, 1.1, 1.5)), 6)
    keys = []
    if lt > 1.4:
        place(b, pcard('p47_b', 600), lerp(-500, 400, back(pr(lt, 1.4, 1.9))), 860, 1, -6); keys.append('p47_b')
        place(b, paper(300, 180), lerp(1500, 800, back(pr(lt, 2.4, 2.9))), 900, 1, 6)
        place(b, TL_('收購', BLK, 90, RED), lerp(1500, 800, back(pr(lt, 2.4, 2.9))), 900, 1, 6)
    reveal(b, script('pre-CBS', CR, 120), 540, 1260, eio(pr(lt, 3.3, 4.4)))
    return b, keys


def s1(t):  # Leo Fender 不是吉他手，卻做出 Telecaster 和 Stratocaster
    lt = t - T[1]; b = bg(CR, t); disc(b, 540, 760, int(lerp(0, 500, eo(pr(lt, 0, .5)))), (226, 205, 170))
    keys = []
    if lt < 3.2:
        place(b, pcard('p47_a', 460), lerp(-600, 540, back(pr(lt, .1, .6))), 620, 1, -4); keys.append('p47_a')
        place(b, pill('Leo Fender', INK, WH, 50), 540, 930, back(pr(lt, .7, 1.1)))
        place(b, pill('不是吉他手', RED, WH, 50), 540, 1060, back(pr(lt, 1.5, 1.9)), -4)
    else:
        for k, (kind, lab, x, c) in enumerate([('tele', 'Telecaster', 330, (226, 180, 90)), ('strat', 'Stratocaster', 750, SUN)]):
            q = back(pr(lt, 3.2 + k * .4, 3.7 + k * .4))
            place(b, strat_body(c, .95, kind), x, 700, q, -5 + 10 * k)
            place(b, TL_(lab, CI, 56, WOOD), x, 1110, 1, 0, eo(pr(lt, 3.6 + k * .4, 4.0 + k * .4)))
    return b, keys


def s2(t):  # 50 年代鏈球菌鼻竇感染，身體很差，考慮賣公司
    lt = t - T[2]; b = bg(WOOD, t); disc(b, 540, 780, int(lerp(0, 500, eo(pr(lt, 0, .45)))), (86, 56, 38))
    place(b, TL_('1950s', SER, 150, GOLD), 540, 300, back(pr(lt, 0, .4)))
    place(b, med_card(pr(lt, .5, 1.1)), lerp(-400, 540, back(pr(lt, .3, .8))), 720, 1, -4)
    place(b, pill('鏈球菌・鼻竇感染', RED, WH, 46), 540, 1030, back(pr(lt, 1.4, 1.8)))
    if lt > 2.6:
        a = eio(pr(lt, 2.6, 3.4)); place(b, factory_icon(CR), 880, lerp(720, 600, a), .5, 0, a)
        place(b, TL_('賣掉？', BLK, 70, CR), 880, 760, 1, 0, a)
    reveal(b, script('poor health', GOLD, 100), 540, 1260, eio(pr(lt, 3.6, 4.6)))
    return b, []


def s3(t):  # 1965 年 1 月，1300 萬美元賣給 CBS
    lt = t - T[3]; b = bg(SUN, t); disc(b, 540, 760, int(lerp(0, 500, eo(pr(lt, 0, .45)))), (190, 96, 30))
    place(b, TL_('1965.1', SER, 130, WOOD), 540, 280, back(pr(lt, 0, .4)))
    place(b, pcard('p47_e', 480), lerp(-500, 330, back(pr(lt, .4, .9))), 700, 1, -5)
    num_roll(b, 0, 1300, pr(lt, 1.0, 2.4), 790, 600, INK, 120)
    place(b, TL_('萬美元', BLK, 54, INK), 790, 710, 1, 0, eo(pr(lt, 2.0, 2.4)))
    sh = math.sin(lt * 80) * 16 * max(0, 1 - pr(lt, 3.2, 3.6)) if lt > 2.9 else 0
    stamp(b, 790 + sh, 880, '賣給 CBS', pr(lt, 2.9, 3.2), RED, 200)
    return b, ['p47_e']


def s4(t):  # 量產：琴頭變大，硝基漆換成聚氨酯
    lt = t - T[4]; b = bg(CR, t); disc(b, 540, 760, int(lerp(0, 500, eo(pr(lt, 0, .45)))), (226, 205, 170))
    place(b, pill('新老闆追求量產', INK, WH, 46), 540, 290, back(pr(lt, 0, .4)))
    place(b, headstock(0.0), 300, 640, 1.3 * back(pr(lt, .4, .8)), -4)
    place(b, TL_('1965 前', BLK, 44, WOOD), 300, 900, 1, 0, eo(pr(lt, .7, 1.0)))
    place(b, headstock(eo(pr(lt, 1.4, 2.4))), 760, 640, 1.3 * back(pr(lt, 1.0, 1.4)), 4)
    place(b, TL_('CBS 大琴頭', BLK, 44, RED), 760, 900, 1, 0, eo(pr(lt, 1.6, 2.0)))
    if lt > 2.8:
        place(b, pill('硝基漆', WOOD, WH, 44), lerp(-300, 330, back(pr(lt, 2.8, 3.2))), 1060, 1)
        d = ImageDraw.Draw(b); p = eo(pr(lt, 3.2, 3.6)); d.line((480, 1060, 480 + 110 * p, 1060), fill=RED, width=12)
        if p >= 1: d.polygon([(590, 1036), (624, 1060), (590, 1084)], fill=RED)
        place(b, pill('聚氨酯', RED, WH, 44), lerp(1400, 760, back(pr(lt, 3.5, 3.9))), 1060, 1)
    return b, []


def s5(t):  # 收藏家分兩派，pre-CBS 通常更值錢
    lt = t - T[5]; b = bg(IND, t); disc(b, 540, 760, int(lerp(0, 500, eo(pr(lt, 0, .45)))), (48, 58, 112))
    keys = []
    for k, (nm, ph, x, rt) in enumerate([('pre-CBS', 'p47_b', 300, -6), ('CBS 時期', 'p47_c', 780, 6)]):
        if lt > k * .6:
            place(b, pcard(ph, 380 if k == 0 else 260), lerp(-500 if k == 0 else 1500, x, back(pr(lt, k * .6, k * .6 + .5))), 620, 1, rt); keys.append(ph)
            place(b, pill(nm, RED if k == 0 else INK, WH, 44), x, 910, back(pr(lt, k * .6 + .4, k * .6 + .8)))
    if lt > 1.8:
        p = pr(lt, 1.8, 3.0); d = ImageDraw.Draw(b)
        for k, (x, hh) in enumerate([(300, 220), (780, 110)]):
            q = eo(pr(p, k * .3, k * .3 + .7)); d.rounded_rectangle((x - 70, 1190 - hh * q, x + 70, 1190), 12, fill=(GOLD if k == 0 else (150, 150, 160)))
        place(b, TL_('通常更值錢', BLK, 56, GOLD), 540, 1270, 1, 0, eo(pr(lt, 2.6, 3.0)))
    return b, keys[-1:]


def s6(t):  # 諷刺：賣掉不久換醫生，病治好了
    lt = t - T[6]; b = bg(CR, t); disc(b, 540, 760, int(lerp(0, 500, eo(pr(lt, 0, .45)))), (226, 205, 170))
    place(b, pill('諷刺的是', RED, WH, 50), 540, 290, back(pr(lt, 0, .35)))
    place(b, med_card(1.0, pr(lt, 1.6, 2.4)), lerp(-400, 540, back(pr(lt, .3, .8))), 720, 1, -3)
    place(b, pill('換了一個醫生', INK, WH, 44), 820, 470, back(pr(lt, .9, 1.3)), 6)
    sh = math.sin(lt * 80) * 16 * max(0, 1 - pr(lt, 2.8, 3.2)) if lt > 2.5 else 0
    stamp(b, 540 + sh, 1060, '治好了', pr(lt, 2.5, 2.8), (40, 150, 80), 210)
    return b, []


def s7(t):  # Music Man、1979 創立 G&L，做吉他到晚年
    lt = t - T[7]; b = bg(WOOD, t); disc(b, 540, 760, int(lerp(0, 500, eo(pr(lt, 0, .45)))), (86, 56, 38))
    keys = []
    if lt > .2:
        place(b, pcard('p47_d', 560), lerp(1500, 540, back(pr(lt, .2, .7))), 600, 1, 4); keys.append('p47_d')
    timeline(b, 1080, [('1965', '賣掉'), ('1975', 'Music Man'), ('1979', 'G&L')], pr(lt, 1.0, 3.2), CR, GOLD)
    reveal(b, script('never stopped', GOLD, 90), 540, 1270, eio(pr(lt, 3.3, 4.3)))
    return b, keys


def s8(t):  # 收藏：pre-CBS 就是 1965 以前
    lt = t - T[8]; b = bg(SUN, t); sw = math.sin(lt * 2.2) * 4
    place(b, pcard('p47_b', 420), lerp(-500, 330, back(pr(lt, 0, .5))), 600, 1, -7 + sw)
    place(b, paper(380, 300), lerp(1500, 770, back(pr(lt, .3, .8))), 600, 1, 6 - sw)
    place(b, TL_('pre-CBS', CI, 70, RED), lerp(1500, 770, back(pr(lt, .3, .8))), 560, 1, 6 - sw)
    place(b, TL_('＝1965 以前', BLK, 56, WOOD), lerp(1500, 770, back(pr(lt, .3, .8))), 660, 1, 6 - sw)
    place(b, TL_('老琴真的比較好？', BLK, 62, WH, 4, WOOD), 540, 930, 1, 0, eo(pr(lt, 1.1, 1.5)))
    for k, (tx, x) in enumerate([('真的比較好', 320), ('只是情懷', 760)]):
        place(b, pill(tx, INK, WH, 46), x, 1060, back(pr(lt, 1.6 + k * .3, 2.0 + k * .3)))
    place(b, TL_('@theguitarstory101', SANS, 44, WH), 540, 1200, 1, 0, eo(pr(lt, 2.8, 3.2)))
    return b, ['p47_b']


SC = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
if __name__ == '__main__':
    run(globals())
