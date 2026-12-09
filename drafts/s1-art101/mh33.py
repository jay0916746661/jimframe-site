"""art101 mh33 格蘭特．伍德《美國哥德式》— S1 紙卡版（2026-12-09）
配音沿用 reel-render 成品，T 由 v3 silencedetect 對時。出處：見 art101_mh33.json 與 caption。"""
from art101_common import *

ep = json.load(open(os.path.join(HERE, '..', '..', 'tools/reel-render/episodes/art101/art101_mh33.json'), encoding='utf-8'))
TITLE = '美國哥德式｜那對農夫是誰'
T = [0.0, 6.1, 12.5, 17.9, 23.45, 28.7, 34.4, 39.9]; DUR = 44.4
LIGHT = [False, True, False, False, True, False, False, False]
CRED = {'33_ag': 'Grant Wood｜American Gothic (1930)｜公有領域',
        '33_house2': 'formulanone｜American Gothic House - Eldon Iowa｜CC BY-SA 2.0',
        '33_house': 'Eric Friedebach｜American Gothic House in Eldon, Iowa｜CC BY 2.0',
        '33_nan': 'Bill Varie, Los Angeles Times｜Nan Wood Graham, 1977｜CC BY 4.0',
        '33_aic': 'Tichnor Brothers｜Art Institute, Michigan Avenue and Adams Street, Chicago｜公有領域'}
F_W = (520, 880, 900, 1000); F_M = (2200, 400, 1060, 1160); WIN = (1480, 160, 480, 1060)


def s0(t):  # 那對農夫其實是妹妹和牙醫
    lt = t; b = bg(IND, t); disc(b, 540, 780, int(480 * back(pr(lt, 0, .45))), DISC[IND])
    a = pr(lt, 1.6, 2.1)
    place(b, frame_card('33_ag', 560), 540, lerp(-600, 820, back(pr(lt, .1, .6))), lerp(1, .5, eio(a)), -2, 1 - eo(pr(lt, 1.6, 2.2)))
    keys = ['33_ag']
    if lt > 2.0:
        place(b, pcard('33_ag', 380, crop=F_W), lerp(-400, 300, back(pr(lt, 2.0, 2.5))), 800, 1, -6)
        place(b, pill('妹妹', RED, WH, 46), 300, 1040, back(pr(lt, 2.4, 2.7)), -6)
    if lt > 3.0:
        place(b, pcard('33_ag', 380, crop=F_M), lerp(1500, 790, back(pr(lt, 3.0, 3.5))), 800, 1, 6)
        place(b, pill('牙醫', GOLD, INK, 46), 790, 1040, back(pr(lt, 3.4, 3.7)), 6)
    place(b, TL_('？', BLK, 200, GOLD, 6, INK), 540, 360, back(pr(lt, 1.0, 1.4)), 0, 1 - eo(pr(lt, 3.8, 4.2)))
    if lt > 4.2: reveal(b, script('his sister & his dentist', CR, 82), 540, 360, eio(pr(lt, 4.2, 5.3)))
    return b, keys


def s1(t):  # 1930 年 Eldon 看到尖窗木屋
    lt = t - T[1]; b = bg(CR, t); disc(b, 540, 820, int(lerp(0, 520, eo(pr(lt, 0, .45)))), DISC[CR])
    yr = int(lerp(1900, 1930, eo(pr(lt, .1, 1.0)))); place(b, TL_(str(yr), SER, 180, RED), 540, 320, 1, 0, eo(pr(lt, .05, .25)))
    place(b, pill('愛荷華州 Eldon', IND, WH, 40), 540, 460, back(pr(lt, 1.0, 1.4)))
    keys = []
    place(b, paper(340, 460), lerp(-400, 300, back(pr(lt, 1.6, 2.1))), 860, 1, -5)
    if lt > 1.6: place(b, window_icon(pr(lt, 2.0, 3.6), INK), lerp(-400, 300, back(pr(lt, 1.6, 2.1))), 850, 1, -5)
    if lt > 3.2:
        place(b, frame_card('33_ag', 460, crop=WIN), lerp(1500, 780, back(pr(lt, 3.2, 3.7))), 860, 1, 5); keys.append('33_ag')
        circle_draw(b, 780, 860, 190, 280, eio(pr(lt, 4.2, 4.9)), RED)
    if lt > 4.6: reveal(b, script('a Gothic window', IND, 84), 540, 1250, eio(pr(lt, 4.6, 5.6)))
    return b, keys


def s2(t):  # 畫想像中住在裡面的人；房子今天還在
    lt = t - T[2]; b = bg(GRN, t); disc(b, 540, 800, int(lerp(0, 520, eo(pr(lt, 0, .45)))), DISC[GRN])
    keys = []
    place(b, easel_icon(CR, PA), lerp(-300, 260, back(pr(lt, .1, .6))), 560, .9, -4)
    place(b, TL_('？', BLK, 110, RED), 260, 520, back(pr(lt, .7, 1.0)))
    if lt > 1.3:
        place(b, pcard('33_house2', 380), lerp(1500, 600, back(pr(lt, 1.3, 1.8))), 640, 1, 4); keys.append('33_house2')
    if lt > 2.6:
        place(b, pcard('33_house', 330), lerp(-500, 440, back(pr(lt, 2.6, 3.1))), 1030, 1, -5); keys.append('33_house')
        stamp(b, 790, 1070, '今天還在', pr(lt, 3.6, 4.0), RED, 180)
    return b, keys


def s3(t):  # 找來 30 出頭的妹妹 Nan，和 60 多歲的牙醫麥奇比
    lt = t - T[3]; b = bg(INK, t); disc(b, 540, 760, int(lerp(0, 500, eo(pr(lt, 0, .4)))), DISC[INK])
    keys = []
    place(b, pcard('33_nan', 360), lerp(-400, 280, back(pr(lt, .1, .6))), 660, 1, -5); keys.append('33_nan')
    place(b, pill('Nan（1977 年）', RED, WH, 36), 280, 920, back(pr(lt, .6, .9)), -5)
    if lt > 1.5:
        place(b, pcard('33_ag', 330, crop=F_M), lerp(1500, 800, back(pr(lt, 1.5, 2.0))), 640, 1, 5); keys.append('33_ag')
        place(b, pill('牙醫麥奇比', GOLD, INK, 36), 800, 900, back(pr(lt, 1.9, 2.2)), 5)
    if lt > 2.8:  # 年齡長條（示意）
        d = ImageDraw.Draw(b); p1 = eo(pr(lt, 2.8, 3.5)); p2 = eo(pr(lt, 3.3, 4.2))
        d.rounded_rectangle((140, 1080, 140 + 330 * p1, 1140), 14, fill=RED); d.rounded_rectangle((140, 1180, 140 + 660 * p2, 1240), 14, fill=GOLD)
        if p1 > .9: d.text((150 + 330, 1110), '30 出頭', font=font(SANS, 40), fill=CR, anchor='lm')
        if p2 > .9: d.text((150 + 660, 1210), '60 多歲', font=font(SANS, 40), fill=CR, anchor='lm')
    return b, keys


def s4(t):  # 兩人從沒同時在畫室，一個一個分開畫
    lt = t - T[4]; b = bg(CR, t); disc(b, 540, 820, int(lerp(0, 520, eo(pr(lt, 0, .4)))), DISC[CR])
    keys = []
    x1 = lerp(-400, 290, back(pr(lt, .1, .6))); place(b, easel_icon(INK, PA), x1, 820, 1.1, -3)
    place(b, pcard('33_ag', 150, m=8, crop=F_W), x1, 720, 1, -3, eo(pr(lt, .6, .9)))
    place(b, pill('第 1 次', RED, WH, 38), x1, 1060, back(pr(lt, .8, 1.1)), -3)
    if lt > 1.6:
        x2 = lerp(1500, 790, back(pr(lt, 1.6, 2.1))); place(b, easel_icon(INK, PA), x2, 820, 1.1, 3)
        place(b, pcard('33_ag', 150, m=8, crop=F_M), x2, 720, 1, 3, eo(pr(lt, 2.1, 2.4))); keys.append('33_ag')
        place(b, pill('第 2 次', IND, WH, 38), x2, 1060, back(pr(lt, 2.3, 2.6)), 3)
    if lt > 3.0:
        d = ImageDraw.Draw(b); q = eo(pr(lt, 3.0, 3.6)); d.line((540, 560, 540, 560 + 560 * q), fill=RED, width=10)
        reveal(b, script('one at a time', IND, 90), 540, 400, eio(pr(lt, 3.6, 4.6)))
    return b, keys


def s5(t):  # 夫妻還是父女？Nan 說父女
    lt = t - T[5]; b = bg(RED, t); disc(b, 540, 820, int(lerp(0, 520, eo(pr(lt, 0, .4)))), DISC[RED])
    vs_cards(b, '夫妻？', '父女？', pr(lt, .1, 1.6), 820, INK, IND)
    if lt > 2.0:
        sh = math.sin(lt * 40) * 8 * max(0, 1 - pr(lt, 2.0, 2.6)); place(b, TL_('吵了幾十年', BLK, 70, CR, 3, INK), 540 + sh, 450, back(pr(lt, 2.0, 2.4)))
    if lt > 3.5:
        stamp(b, 790, 1030, 'Nan：父女', pr(lt, 3.5, 3.9), GOLD, 150)
    return b, []


def s6(t):  # 並肩站著的最有名一對，作畫時其實從沒站在一起
    lt = t - T[6]; b = bg(GRN, t); disc(b, 540, 800, int(lerp(0, 520, eo(pr(lt, 0, .4)))), DISC[GRN])
    place(b, frame_card('33_ag', 700), 540, lerp(-600, 820, back(pr(lt, 0, .5))), 1, 0)
    keys = ['33_ag']
    if lt > 1.5:
        d = ImageDraw.Draw(b); q = eo(pr(lt, 1.5, 2.3))
        for k in range(int(26 * q)): d.line((560, 420 + k * 30, 560, 435 + k * 30), fill=GOLD, width=10)
    if lt > 2.6: reveal(b, script('never side by side', CR, 90), 540, 300, eio(pr(lt, 2.6, 3.8)))
    return b, keys


def s7(t):  # 你覺得比較像夫妻還是父女？
    lt = t - T[7]; b = bg(IND, t); disc(b, 540, 820, int(lerp(0, 520, eo(pr(lt, 0, .4)))), DISC[IND])
    place(b, pcard('33_aic', 300), 540, lerp(-300, 430, back(pr(lt, 0, .5))), 1, -3)
    place(b, pill('芝加哥藝術博物館', RED, WH, 34), 540, 600, back(pr(lt, .5, .8)), -3)
    vs_cards(b, '夫妻', '父女', pr(lt, 1.0, 2.8), 960)
    if lt > 3.0: reveal(b, script('Which one?', CR, 100), 540, 1240, eio(pr(lt, 3.0, 4.0)))
    return b, ['33_aic']


SC = [s0, s1, s2, s3, s4, s5, s6, s7]
if __name__ == '__main__':
    run(globals())
