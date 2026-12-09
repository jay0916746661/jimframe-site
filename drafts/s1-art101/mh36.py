"""art101 mh36 傑利柯《梅杜莎之筏》— S1 紙卡版（2026-12-09）
配音沿用 reel-render 成品，T 由 v3 silencedetect 對時。出處：見 art101_mh36.json 與 caption。"""
from art101_common import *

ep = json.load(open(os.path.join(HERE, '..', '..', 'tools/reel-render/episodes/art101/art101_mh36.json'), encoding='utf-8'))
TITLE = '梅杜莎之筏｜一則新聞'
T = [0.0, 5.5, 10.75, 14.4, 18.35, 21.9, 25.2, 28.75, 35.45]; DUR = 39.83
LIGHT = [False, True, False, False, True, False, False, True, False]
CRED = {'36_full': 'Théodore Géricault｜Le Radeau de la Méduse (1818–19)｜公有領域',
        '36_revolt': 'Lasteyrie／Lecomte｜Naufrage de la frégate la Méduse（版畫）｜公有領域',
        '36_plan': 'Alexandre Corréard｜Plan du Radeau de la Méduse｜公有領域',
        '36_survivors': 'Théodore Géricault｜為生還者 Corréard 與 Savigny 畫的習作｜The Met｜CC0',
        '36_sketch': 'Théodore Géricault｜Le Radeau de la Méduse esquisse｜公有領域',
        '36_deathbed': 'Théodore Géricault｜Letellier 將軍臨終｜The Met｜CC0',
        '36_study': 'Théodore Géricault｜Portrait Study, c. 1818–19（Getty）｜公有領域'}
FLAG = (2240, 200, 880, 1120); FRONT = (320, 1520, 1760, 1100)


def s0(t):  # 巨大的船難畫，畫的不是神話，是新聞
    lt = t; b = bg(IND, t); disc(b, 540, 780, int(480 * back(pr(lt, 0, .45))), DISC[IND])
    place(b, frame_card('36_full', 520), 540, lerp(-600, 800, back(pr(lt, .1, .6))), 1, -2)
    if lt > 1.6:
        place(b, TL_('神話', BLK, 110, CR, 4, INK), 300, 330, back(pr(lt, 1.6, 2.0)), -5)
        d = ImageDraw.Draw(b); q = eo(pr(lt, 2.4, 2.8)); d.line((170, 330, 170 + 260 * q, 330), fill=RED, width=18)
    stamp(b, 760, 340, '新聞', pr(lt, 3.0, 3.4), RED, 200)
    if lt > 3.8: reveal(b, script('it was news', CR, 92), 540, 1250, eio(pr(lt, 3.8, 4.8)))
    return b, ['36_full']


def s1(t):  # 1816 年 7 月，梅杜莎號在西非外海擱淺
    lt = t - T[1]; b = bg(CR, t); disc(b, 540, 820, int(lerp(0, 520, eo(pr(lt, 0, .45)))), DISC[CR])
    yr = int(lerp(1790, 1816, eo(pr(lt, .1, 1.0)))); place(b, TL_(str(yr), SER, 180, RED), 540, 310, 1, 0, eo(pr(lt, .05, .25)))
    place(b, pill('7 月', INK, WH, 40), 790, 420, back(pr(lt, .9, 1.2)), 6)
    keys = []
    d = ImageDraw.Draw(b); q = eo(pr(lt, 1.2, 1.7)); d.ellipse((140, 800 - 50 * q, 940, 900 + 50 * q), fill=(214, 190, 140))  # 沙洲
    tilt = lerp(0, -14, eo(pr(lt, 1.8, 2.6))) + (math.sin(lt * 30) * 2 if 1.8 < lt < 2.6 else 0)
    place(b, ship_icon(tilt, IND, 1.1), lerp(1400, 560, eo(pr(lt, .6, 1.8))), 700, 1, 0)
    place(b, pill('擱淺', RED, WH, 44), 820, 560, back(pr(lt, 2.6, 2.9)))
    if lt > 3.2:
        place(b, pcard('36_revolt', 300), lerp(-400, 300, back(pr(lt, 3.2, 3.7))), 1100, 1, -5); keys.append('36_revolt')
        place(b, pill('西非外海', IND, WH, 38), 780, 1150, back(pr(lt, 3.8, 4.1)), 4)
    return b, keys


def s2(t):  # 140 多人被放上一艘臨時木筏
    lt = t - T[2]; b = bg(GRN, t); disc(b, 540, 800, int(lerp(0, 520, eo(pr(lt, 0, .45)))), DISC[GRN])
    place(b, pcard('36_plan', 560), lerp(-500, 320, back(pr(lt, .1, .6))), 840, 1, -4)
    num_roll(b, 0, 140, pr(lt, .6, 1.8), 760, 560, GOLD, 170, '+')
    place(b, TL_('人', BLK, 70, CR), 760, 700, 1, 0, eo(pr(lt, 1.6, 1.9)))
    place(b, pill('臨時拼成的木筏', RED, WH, 40), 760, 900, back(pr(lt, 2.0, 2.4)), 4)
    return b, ['36_plan']


def s3(t):  # 漂流 13 天後只剩 15 人
    lt = t - T[3]; b = bg(INK, t); disc(b, 540, 760, int(lerp(0, 500, eo(pr(lt, 0, .4)))), DISC[INK])
    place(b, TL_('13 天', BLK, 90, CR), 540, 330, back(pr(lt, .1, .5)))
    dots_grid(b, 140, 15, eo(pr(lt, 1.3, 2.4)), 540, 790, 14, 54, 16, CR, GOLD)
    if lt > 2.4:
        num_roll(b, 140, 15, pr(lt, 1.3, 2.4), 540, 1230, GOLD, 120, ' 人')
    return b, []


def s4(t):  # 傑利柯找來 2 位生還者當面訪談
    lt = t - T[4]; b = bg(CR, t); disc(b, 540, 820, int(lerp(0, 520, eo(pr(lt, 0, .4)))), DISC[CR])
    place(b, pcard('36_survivors', 400), 540, lerp(-500, 760, back(pr(lt, .1, .6))), 1, -3)
    place(b, pill('2 位生還者', RED, WH, 44), 540, 1040, back(pr(lt, .9, 1.2)), -3)
    for k, (x, rot) in enumerate([(220, -8), (860, 8)]):
        q = back(pr(lt, 1.6 + k * .5, 2.0 + k * .5))
        if q > 0:
            c = Image.new('RGBA', (170, 130), (0, 0, 0, 0)); dd = ImageDraw.Draw(c)
            dd.rounded_rectangle((0, 0, 169, 100), 30, fill=IND + (255,)); dd.polygon([(40, 95), (70, 95), (30, 128)], fill=IND + (255,))
            for j in range(3): dd.ellipse((40 + j * 35, 42, 56 + j * 35, 58), fill=WH + (255,))
            place(b, c, x, 430, q, rot)
    return b, ['36_survivors']


def s5(t):  # 和船上的木匠一起做出木筏模型
    lt = t - T[5]; b = bg(RED, t); disc(b, 540, 800, int(lerp(0, 520, eo(pr(lt, 0, .4)))), DISC[RED])
    place(b, paper(640, 520), 540, 760, back(pr(lt, 0, .4)), -2)
    place(b, raft_icon(pr(lt, .3, 2.2)), 540, 790, .95, -2)
    place(b, pill('木筏模型', INK, WH, 44), 540, 1080, back(pr(lt, 2.2, 2.5)), -2)
    keys = []
    if lt > 2.4:
        place(b, pcard('36_sketch', 220), lerp(1400, 860, back(pr(lt, 2.4, 2.8))), 420, 1, 6); keys.append('36_sketch')
    return b, keys


def s6(t):  # 跑到醫院和停屍間，觀察垂死的人
    lt = t - T[6]; b = bg(GRN, t); disc(b, 540, 800, int(lerp(0, 520, eo(pr(lt, 0, .4)))), DISC[GRN])
    keys = []
    place(b, pcard('36_deathbed', 380), lerp(-500, 380, back(pr(lt, .1, .6))), 720, 1, -5); keys.append('36_deathbed')
    d = ImageDraw.Draw(b); q = back(pr(lt, .8, 1.2))
    if q > 0:  # 醫院十字
        c = Image.new('RGBA', (160, 160), (0, 0, 0, 0)); dd = ImageDraw.Draw(c); dd.rounded_rectangle((0, 0, 159, 159), 26, fill=PA + (255,))
        dd.rectangle((62, 26, 98, 134), fill=RED + (255,)); dd.rectangle((26, 62, 134, 98), fill=RED + (255,)); place(b, c, 840, 420, q, 6)
    if lt > 1.6:
        place(b, pcard('36_study', 330), lerp(1500, 760, back(pr(lt, 1.6, 2.1))), 990, 1, 5); keys.append('36_study')
    if lt > 2.6: reveal(b, script('from life', CR, 92), 300, 1230, eio(pr(lt, 2.6, 3.4)))
    return b, keys


def s7(t):  # 1819 年展出時畫名只寫《船難場景》
    lt = t - T[7]; b = bg(CR, t); disc(b, 540, 820, int(lerp(0, 520, eo(pr(lt, 0, .4)))), DISC[CR])
    yr = int(lerp(1816, 1819, eo(pr(lt, .1, .7)))); place(b, TL_(str(yr), SER, 160, RED), 540, 300, 1, 0, eo(pr(lt, .05, .25)))
    place(b, frame_card('36_full', 400), 540, lerp(-500, 640, back(pr(lt, .4, .9))), 1, -2)
    if lt > 1.4:  # 展覽標籤卡
        c = paper(480, 170).copy(); dd = ImageDraw.Draw(c); dd.text((c.width / 2, c.height / 2 - 4), '《船難場景》', font=font(BLK, 56), fill=INK, anchor='mm')
        place(b, c, 330, 1010, back(pr(lt, 1.4, 1.8)), -4)
    if lt > 3.0:
        arrow(b, 560, 1010, 700, 1010, eo(pr(lt, 3.0, 3.4)), RED, 10, 30)
        stamp(b, 840, 1010, '梅杜莎號', pr(lt, 3.6, 4.0), RED, 150)
    if lt > 4.6: reveal(b, script('everyone knew', IND, 86), 540, 1250, eio(pr(lt, 4.6, 5.6)))
    return b, ['36_full']


def s8(t):  # 比較像藝術還是新聞？
    lt = t - T[8]; b = bg(IND, t); disc(b, 540, 820, int(lerp(0, 520, eo(pr(lt, 0, .4)))), DISC[IND])
    place(b, pcard('36_full', 300, crop=FLAG), 540, lerp(-300, 470, back(pr(lt, 0, .5))), 1, -3)
    vs_cards(b, '藝術', '新聞', pr(lt, .9, 2.6), 980)
    if lt > 2.8: reveal(b, script('Art or news?', CR, 100), 540, 1250, eio(pr(lt, 2.8, 3.8)))
    return b, ['36_full']


SC = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
if __name__ == '__main__':
    run(globals())
