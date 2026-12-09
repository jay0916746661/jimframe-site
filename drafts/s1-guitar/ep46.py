"""六弦101 EP46 Fender 差點只剩日本 — S1 紙卡版（2026-12-09）
出處：en.wikipedia.org/wiki/Fender_(company)（1985 年 Schultz 與員工、投資人以 1250 萬美元買下，不含 Fullerton 老廠）
      fender.com/fender-about.html（起步沒有廠房與機器）
      reverb.com/news/a-brief-history-of-squier-and-the-origins-of-fender-mij（Fender Japan 代工、年底 Corona 新廠約 20 英里、1985 多數日本製）
      fgnguitars.com/about-us/（FujiGen 在長野松本）
      ocweekly.com/?p=191707（Fullerton 老廠後來改成餐廳與修車廠）"""
import sys
sys.path.insert(0, '/home/claude/g3')
from gs_common import *

ep = load_ep(46)
HL = [['日本'], ['CBS', '20 年'], ['賣掉'], ['Bill Schultz'], ['1250 萬美元'], ['富士弦'], ['Corona'], ['餐廳', '汽車修理廠'], ['Made in Japan']]
for l, h in zip(ep['lines'], HL): l['hl'] = h
TITLE = 'Fender 差點只剩日本'
_tm = json.load(open('/home/claude/g3/out/ep46_s1timing.json'))
T = [0.0] + [s - .15 for s in _tm['starts'][1:]]; DUR = _tm['dur']
LIGHT = [False, True, False, True, True, False, True, False, True]
CRED = {'p46_a': 'Hackbarth｜1985 Contemporary Stratocaster（日本製）｜公有領域',
        'p46_e': 'Americasroof｜CBS Building, New York｜CC BY-SA 3.0',
        'p46_b': 'Shunichi kouroki｜FujiGen 琴頭商標｜CC BY 2.0',
        'p46_d': 'miheco｜Fender Museum, Corona, California｜CC BY-SA 2.0',
        'p46_f': 'Eden, Janine and Jim｜Fender Stratocaster 琴頭（博物館展示）｜CC BY 2.0'}

from map3d import MapClip
_MC = MapClip(ep['D']['map'])
_mcache = {}
def mapcard(p):
    k = round(p, 2)
    if k not in _mcache: _mcache[k] = imgcard(_MC.frame(min(1, p)).resize((540, 600), Image.LANCZOS))
    return _mcache[k]


def s0(t):  # 1985 年賣出的 Fender，大多是日本做的
    lt = t; b = bg(IND, t); disc(b, 540, 760, int(470 * back(pr(lt, 0, .45))), (48, 58, 112))
    num_roll(b, 1950, 1985, pr(lt, .2, 1.2), 540, 330, GOLD, 190, '', '{}')
    keys = []
    if lt > .9:
        place(b, pcard('p46_a', 560), lerp(-400, 340, back(pr(lt, .9, 1.4))), 860, 1, -6); keys.append('p46_a')
    if lt > 1.6:
        place(b, pill('Made in Japan', RED, WH, 52), lerp(1500, 760, back(pr(lt, 1.6, 2.1))), 760, 1, 6)
        place(b, pill('大多數', CR, INK, 46), 760, 900, back(pr(lt, 2.4, 2.8)), 6)
    reveal(b, script('Made in Japan?', CR, 104), 540, 1270, eio(pr(lt, 2.8, 4.0)))
    return b, keys


def s1(t):  # 1965 起屬於 CBS 整整 20 年
    lt = t - T[1]; b = bg(CR, t); disc(b, 540, 760, int(lerp(0, 500, eo(pr(lt, 0, .5)))), (226, 205, 170))
    place(b, pcard('p46_e', 520), lerp(-500, 300, back(pr(lt, .1, .6))), 640, 1, -5)
    place(b, TL_('CBS', BLK, 150, IND), lerp(1500, 780, back(pr(lt, .6, 1.1))), 560, 1, 5)
    place(b, TL_('美國媒體集團', SANS, 44, RED), 780, 680, 1, 5, eo(pr(lt, 1.1, 1.5)))
    timeline(b, 1080, [('1965', 'CBS 買下'), ('1975', ''), ('1985', '20 年後')], pr(lt, 1.6, 3.6), INK, RED)
    reveal(b, script('twenty years', RED, 90), 540, 1290, eio(pr(lt, 3.8, 4.8)))
    return b, ['p46_e']


def s2(t):  # 80 年代經營不善，CBS 決定賣掉
    lt = t - T[2]; b = bg(WOOD, t); disc(b, 540, 780, int(lerp(0, 500, eo(pr(lt, 0, .4)))), (86, 56, 38))
    place(b, factory_icon(CR, eo(pr(lt, .1, 1.1))), 540, 640, 1.2)
    d = ImageDraw.Draw(b); p = eio(pr(lt, 1.2, 2.4))  # 下滑折線
    pts = [(180, 860), (330, 880), (470, 930), (620, 960), (760, 1040), (900, 1110)]
    n = max(1, int(len(pts) * p))
    if p > 0: d.line(pts[:n + 1] if n < len(pts) else pts, fill=RED, width=16, joint='curve')
    if p >= 1: d.polygon([(900, 1150), (930, 1080), (860, 1090)], fill=RED)
    sh = math.sin(lt * 80) * 16 * max(0, 1 - pr(lt, 3.0, 3.4)) if lt > 2.7 else 0
    stamp(b, 540 + sh, 1020, '出售', pr(lt, 2.7, 3.0), RED, 240)
    reveal(b, script('up for sale', GOLD, 96), 540, 1280, eio(pr(lt, 3.6, 4.6)))
    return b, []


def s3(t):  # 1985 Bill Schultz 帶員工和投資人買下
    lt = t - T[3]; b = bg(SUN, t); disc(b, 540, 780, int(lerp(0, 500, eo(pr(lt, 0, .45)))), (190, 96, 30))
    place(b, TL_('1985', SER, 170, WOOD), 540, 300, back(pr(lt, 0, .4)))
    place(b, pill('總裁 Bill Schultz', INK, WH, 50), 540, 470, back(pr(lt, .5, .9)))
    people(b, 540, 680, 16, pr(lt, 1.0, 2.6), CR)
    place(b, pill('員工＋投資人', WOOD, WH, 44), 540, 960, back(pr(lt, 2.5, 2.9)))
    if lt > 3.0:
        xx = lerp(1500, 540, back(pr(lt, 3.0, 3.5)))
        place(b, paper(520, 150), xx, 1120, 1, -3); place(b, TL_('買下 Fender', BLK, 76, RED), xx, 1120, 1, -3)
    return b, []


def s4(t):  # 1250 萬美元，但老工廠和機器不在交易裡
    lt = t - T[4]; b = bg(CR, t); disc(b, 540, 760, int(lerp(0, 500, eo(pr(lt, 0, .45)))), (226, 205, 170))
    num_roll(b, 0, 1250, pr(lt, .1, 1.4), 470, 330, RED, 190)
    place(b, TL_('萬美元', BLK, 64, WOOD), 860, 360, 1, 0, eo(pr(lt, .9, 1.3)))
    x = lerp(-400, 540, back(pr(lt, 1.8, 2.3)))
    place(b, paper(640, 520), x, 780, 1, -3); place(b, factory_icon(WOOD), x, 740, 1, -3)
    place(b, TL_('Fullerton 老廠＋機器', BLK, 44, WOOD), x, 970, 1, -3)
    strike(b, 260, 1010, 820, 560, eio(pr(lt, 3.0, 3.5)), RED, 26)
    place(b, pill('不在交易裡', RED, WH, 50), 540, 1150, back(pr(lt, 3.6, 4.0)))
    return b, []


def s5(t):  # 只好讓日本長野的富士弦代工
    lt = t - T[5]; b = bg(IND, t); disc(b, 540, 780, int(lerp(0, 500, eo(pr(lt, 0, .45)))), (48, 58, 112))
    keys = []
    if lt < 2.6:
        place(b, pcard('p46_b', 400), lerp(-600, 540, back(pr(lt, .1, .6))), 560, 1, -4); keys.append('p46_b')
        place(b, pill('長野・富士弦 FujiGen', RED, WH, 46), 540, 830, back(pr(lt, .7, 1.1)))
        place(b, TL_('代工所有吉他', BLK, 84, CR), 540, 1000, 1, 0, eo(pr(lt, 1.3, 1.7)))
    else:
        place(b, mapcard(.3 + .7 * pr(lt, 2.6, 6.0)), lerp(1500, 540, back(pr(lt, 2.6, 3.1))), 760, 1, -2)
        place(b, TL_('跨海生產', BLK, 70, GOLD), 540, 1250, 1, 0, eo(pr(lt, 3.4, 3.8)))
    return b, keys


def s6(t):  # 年底才在約 30 公里外的 Corona 開新廠
    lt = t - T[6]; b = bg(CR, t); disc(b, 540, 760, int(lerp(0, 500, eo(pr(lt, 0, .45)))), (226, 205, 170))
    d = ImageDraw.Draw(b); y = 420; p = eio(pr(lt, .4, 1.6))
    d.ellipse((150 - 22, y - 22, 150 + 22, y + 22), fill=WOOD)
    place(b, TL_('Fullerton', BLK, 44, WOOD), 150 + 40, y + 70, 1, 0, eo(pr(lt, .1, .4)))
    if p > 0:
        x1 = 150 + 780 * p
        for k in range(int((x1 - 180) / 40)): d.line((180 + k * 40, y, 200 + k * 40, y), fill=RED, width=10)
    if p >= 1:
        d.ellipse((930 - 26, y - 26, 930 + 26, y + 26), fill=RED)
        place(b, TL_('Corona', BLK, 50, RED), 880, y + 70, 1, 0, eo(pr(lt, 1.6, 1.9)))
        place(b, pill('約 30 公里', INK, WH, 42), 540, y - 90, back(pr(lt, 1.7, 2.1)))
    keys = []
    if lt > 2.3:
        place(b, pcard('p46_d', 400), lerp(1500, 540, back(pr(lt, 2.3, 2.8))), 850, 1, 3); keys.append('p46_d')
        place(b, pill('1985 年底・美國新廠', RED, WH, 42), 540, 1150, back(pr(lt, 3.0, 3.4)))
    return b, keys


def s7(t):  # 冷知識：Fullerton 老廠後來變成餐廳和修車廠
    lt = t - T[7]; b = bg(WOOD, t); disc(b, 540, 780, int(lerp(0, 500, eo(pr(lt, 0, .45)))), (86, 56, 38))
    place(b, pill('冷知識', GOLD, INK, 50), 540, 300, back(pr(lt, 0, .35)))
    num_roll(b, 1953, 1985, pr(lt, .4, 1.6), 540, 450, CR, 110, '', '1953–{}')
    a = eio(pr(lt, 2.0, 2.6))
    place(b, factory_icon(CR), 540, 740, lerp(1.1, .6, a), 0, 1 - .5 * a)
    if lt > 2.4:
        for k, (lab, x) in enumerate([('餐廳', 300), ('汽車修理廠', 780)]):
            xx = lerp(540, x, back(pr(lt, 2.4 + k * .3, 2.9 + k * .3)))
            place(b, paper(380, 260), xx, 1000, 1, -5 + 10 * k); place(b, TL_(lab, BLK, 58 if k == 0 else 48, WOOD), xx, 1000, 1, -5 + 10 * k)
    reveal(b, script('a legend, repurposed', GOLD, 80), 540, 1260, eio(pr(lt, 3.4, 4.6)))
    return b, []


def s8(t):  # 收藏：看到 Made in Japan 的 Fender
    lt = t - T[8]; b = bg(SUN, t); sw = math.sin(lt * 2.2) * 4
    place(b, pcard('p46_f', 360), lerp(-500, 330, back(pr(lt, 0, .5))), 620, 1, -6 + sw)
    place(b, pcard('p46_a', 420), lerp(1500, 760, back(pr(lt, .3, .8))), 640, 1, 6 - sw)
    keys = ['p46_f'] if lt < .3 else ['p46_a']
    place(b, TL_('你的 Fender 哪裡做的？', BLK, 62, WH, 4, WOOD), 540, 930, 1, 0, eo(pr(lt, 1.0, 1.4)))
    for k, (tx, x) in enumerate([('美國', 260), ('日本', 540), ('墨西哥', 820)]):
        place(b, pill(tx, INK, WH, 46), x, 1060, back(pr(lt, 1.5 + k * .3, 1.9 + k * .3)))
    place(b, TL_('@theguitarstory101', SANS, 44, WH), 540, 1200, 1, 0, eo(pr(lt, 2.8, 3.2)))
    return b, keys


SC = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
if __name__ == '__main__':
    run(globals())
