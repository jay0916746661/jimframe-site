"""爵士101 EP59 馬桶吸盤弱音器｜五金行來的哇哇聲 — S1 紙卡版（2026-12-09）
出處：en.wikipedia.org/wiki/Bubber_Miley（Ellington 樂團 1924–1929、growl＋plunger、jungle sound、受 King Oliver 啟發）
      en.wikipedia.org/wiki/Plunger_mute（原為馬桶吸盤拆柄、樂器行有專用吸盤弱音器、也有人用五金行吸盤）
配音沿用原片（jz40 EP59.mp3），T＝每句開口前 0.25 秒。"""
from jz_common import *

TITLE = '五金行來的哇哇聲'
T = [0.0, 5.42, 10.28, 14.9, 18.08, 22.94, 27.5, 31.94, 36.32, 39.86]; DUR = 45.8
LIGHT = [False, True, False, False, False, True, False, True, False, False]
LINES = [
    ('小號那種哇哇、像在說話的聲音，是靠一個馬桶吸盤吹出來的。', 'That wah-wah, talking trumpet sound comes from a toilet plunger.', ['馬桶吸盤']),
    ('二十年代末的紐約，Duke Ellington 的樂團每晚在俱樂部演出。', "In late-1920s New York, Duke Ellington's band played a club every night.", ['Duke Ellington']),
    ('小號手 Bubber Miley 手上，拿著一個拆掉木柄的橡膠吸盤。', 'Trumpeter Bubber Miley held a rubber plunger with the wooden handle removed.', ['Bubber Miley']),
    ('他把吸盤在喇叭口前一開一合。', 'He opened and closed it in front of the bell.', ['一開一合']),
    ('聲音從悶住變成打開，像人在哭、在笑、在吼。', 'The sound went from muffled to open, like someone crying, laughing, growling.', ['哭', '笑', '吼']),
    ('這招他是跟更早的前輩學的，但他把它吹得最有名。', 'He learned the trick from earlier players, but he made it famous.', ['最有名']),
    ('Ellington 樂團被叫做叢林風格的聲音，就是從這裡來的。', "The Ellington band's so-called jungle sound grew out of this.", ['叢林風格']),
    ('現在樂器行還買得到專門給小號用的吸盤弱音器。', 'Music shops today still sell plunger mutes made for trumpet.', ['吸盤弱音器']),
    ('也有樂手直接去五金行，買真的馬桶吸盤。', 'Some players still just buy a real plunger at the hardware store.', ['五金行']),
    ('下次聽到小號在哇哇叫，想想那個馬桶吸盤。', 'Next time a trumpet goes wah-wah, think of that plunger.', ['馬桶吸盤']),
]
CRED = {'plunger': 'Tim Reckmann｜Plunger｜CC BY 2.0',
        'duke': '作者不詳｜Duke Ellington - publicity｜公有領域',
        'harlemmap': 'E. Simms Campbell｜A night-club map of Harlem（1932）｜公有領域',
        'miley': '作者不詳｜James "Bubber" Miley（約 1920–25）｜公有領域',
        'mute': 'DrTrumpet｜Trumpet Plunger Mute｜CC BY-SA 4.0'}


def s0(t):  # 哇哇的說話聲 → 馬桶吸盤
    lt = t; b = bg(NV, t); disc(b, 540, 780, int(470 * back(pr(lt, 0, .45))), (34, 48, 88))
    sh = math.sin(lt * 50) * 16 * max(0, 1 - pr(lt, .7, 1.1))
    place(b, TL_('哇', BLK, 260, GOLD, 8, INK), 330 + sh, 420, back(pr(lt, .1, .45)), -10)
    place(b, TL_('哇', BLK, 260, GOLD, 8, INK), 750 - sh, 470, back(pr(lt, .35, .7)), 12)
    keys = []
    if lt > 1.4:
        place(b, pcard('plunger', 420), 540, lerp(-500, 900, back(pr(lt, 1.4, 1.9))), 1, -6); keys.append('plunger')
    if lt > 2.9:
        circle_draw(b, 470, 860, 230, 200, eio(pr(lt, 2.9, 3.6)), RED, 12)
        place(b, pill('馬桶吸盤', RED, WH, 48), 780, 1120, back(pr(lt, 3.3, 3.7)), 6)
    reveal(b, script('wah-wah', CR, 120), 540, 1290, eio(pr(lt, 3.8, 4.8)))
    return b, keys


def s1(t):  # 二十年代末的紐約，Ellington 每晚在俱樂部
    lt = t - T[1]; b = bg(CR, t, BRASS); disc(b, 540, 800, int(lerp(0, 520, eo(pr(lt, 0, .5)))), (226, 210, 178))
    yr = int(lerp(1900, 1927, eo(pr(lt, .1, 1.1))))
    place(b, TL_('1920s' if lt > 1.15 else str(yr), SER, 160, NV), 540, 290, 1, 0, eo(pr(lt, .05, .25)))
    keys = []
    if lt < 2.6:
        place(b, pcard('harlemmap', 520), lerp(-600, 540, back(pr(lt, .4, .9))), 760, 1, -4); keys.append('harlemmap')
        place(b, pill('Harlem 夜店地圖・1932', INK, WH, 34), 540, 1110, back(pr(lt, .9, 1.3)))
    else:
        a = eio(pr(lt, 2.6, 3.0))
        place(b, pcard('harlemmap', 380), lerp(540, 300, a), lerp(760, 720, a), 1, lerp(-4, -8, a))
        place(b, pcard('duke', 430), lerp(1500, 770, back(pr(lt, 2.7, 3.2))), 760, 1, 6); keys.append('duke')
        place(b, pill('每晚演出', RED, WH, 44), 770, 1080, back(pr(lt, 3.3, 3.7)), 6)
    reveal(b, script('New York, late 1920s', NV, 64), 540, 1290, eio(pr(lt, 1.2, 2.4)))
    return b, keys


def s2(t):  # Bubber Miley 拿著拆掉木柄的吸盤
    lt = t - T[2]; b = bg(TEAL, t, CR); disc(b, 540, 800, int(lerp(0, 520, eo(pr(lt, 0, .45)))), (16, 86, 96))
    place(b, pcard('miley', 360, circle=True), lerp(-400, 310, back(pr(lt, 0, .5))), 640, 1, -4)
    place(b, TL_('Bubber Miley', CI, 64, CR), 310, 940, 1, -4, eo(pr(lt, .5, .9)))
    hp = 1 - eio(pr(lt, 2.4, 3.2))
    place(b, paper(380, 520), 790, lerp(-500, 760, back(pr(lt, .9, 1.4))), 1, 5)
    place(b, plunger_icon(hp, .8), 790, lerp(-500, 760, back(pr(lt, .9, 1.4))), 1, 5)
    if lt > 1.8 and lt < 2.5: strike(b, 690, 560, 890, 760, eio(pr(lt, 1.8, 2.2)), RED, 18)
    if lt > 2.4: place(b, pill('拆掉木柄', RED, WH, 44), 790, 1090, back(pr(lt, 2.4, 2.8)), 5)
    return b, ['miley']


def s3(t):  # 在喇叭口前一開一合（示意圖）
    lt = t - T[3]; b = bg(INK, t); disc(b, 540, 780, int(lerp(0, 500, eo(pr(lt, 0, .4)))), (40, 40, 52))
    op = .5 + .5 * math.sin(lt * 6) if lt > .9 else 1
    place(b, trumpet_icon(op, GOLD, True, 1.05), lerp(-500, 520, back(pr(lt, 0, .55))), 740, 1, -4)
    place(b, pill('開', TEAL, WH, 48), 820, 470, back(pr(lt, 1.0, 1.3)) * (1 if op > .5 else .7))
    place(b, pill('合', RED, WH, 48), 960, 470, back(pr(lt, 1.3, 1.6)) * (1 if op <= .5 else .7))
    reveal(b, script('open, close, open', GOLD, 84), 540, 1260, eio(pr(lt, 1.6, 2.7)))
    return b, []


def s4(t):  # 悶住 → 打開，像哭、笑、吼（波形示意）
    lt = t - T[4]; b = bg(RED, t, CR); disc(b, 540, 760, int(lerp(0, 500, eo(pr(lt, 0, .4)))), (130, 36, 24))
    m = eio(pr(lt, .8, 1.8))
    place(b, paper(900, 420), 540, 600, back(pr(lt, 0, .45)), -2)
    place(b, wave_icon(lt, m, min(1, pr(lt, .1, .7) * 1.2), NV), 540, 600, 1, -2)
    place(b, TL_('悶住' if m < .5 else '打開', BLK, 58, RED), 540, 420, 1, -2, eo(pr(lt, .2, .5)))
    for k, (tx, x, c) in enumerate([('哭', 270, TEAL), ('笑', 540, GOLD), ('吼', 810, INK)]):
        st = 2.3 + k * .3 if k < 2 else 3.9
        place(b, TL_(tx, BLK, 170, WH, 6, c), x, 1010, back(pr(lt, st, st + .35)), [-8, 0, 8][k])
    return b, []


def s5(t):  # 跟前輩學的，但他吹得最有名
    lt = t - T[5]; b = bg(CR, t, BRASS); disc(b, 540, 800, int(lerp(0, 520, eo(pr(lt, 0, .5)))), (226, 210, 178))
    place(b, paper(360, 300), lerp(-400, 260, back(pr(lt, 0, .5))), 660, 1, -6)
    place(b, TL_('前輩', BLK, 90, NV), lerp(-400, 260, back(pr(lt, 0, .5))), 640, 1, -6)
    place(b, TL_('earlier players', CI, 40, BRASS), lerp(-400, 260, back(pr(lt, 0, .5))), 730, 1, -6)
    arrow(b, 450, 680, 560, eo(pr(lt, .9, 1.4)), NV)
    place(b, pcard('miley', 300, circle=True), lerp(1500, 790, back(pr(lt, 1.3, 1.8))), 660, 1, 5)
    sh = math.sin(lt * 80) * 16 * max(0, 1 - pr(lt, 2.9, 3.3)) if lt > 2.5 else 0
    stamp(b, 600 + sh, 990, '最有名', pr(lt, 2.5, 2.9), RED, 180)
    return b, (['miley'] if lt > 1.3 else [])


def s6(t):  # Ellington 樂團的「叢林風格」
    lt = t - T[6]; b = bg((24, 60, 40), t, GOLD); disc(b, 540, 780, int(lerp(0, 500, eo(pr(lt, 0, .45)))), (34, 80, 54))
    r = random.Random(3); d = ImageDraw.Draw(b)
    for k in range(14):  # 葉子示意慢慢長出
        p = eo(pr(lt, .1 + k * .06, .5 + k * .06))
        if p <= 0: continue
        cx = 540 + math.cos(k * 2.4) * (300 + r.random() * 160); cy = 760 + math.sin(k * 2.4) * (260 + r.random() * 120); s = 90 * p
        d.ellipse((cx - s, cy - s * .45, cx + s, cy + s * .45), fill=(60 + k * 4, 140, 70))
    place(b, pcard('duke', 420), 540, lerp(-500, 740, back(pr(lt, .4, .9))), 1, -3)
    place(b, TL_('JUNGLE', BLK, 110, GOLD, 5, INK), 540, 1080, back(pr(lt, 1.6, 2.0)))
    reveal(b, script('jungle sound', CR, 92), 540, 1250, eio(pr(lt, 2.2, 3.2)))
    return b, (['duke'] if lt > .4 else [])


def s7(t):  # 樂器行還買得到吸盤弱音器
    lt = t - T[7]; b = bg(CR, t, BRASS); disc(b, 540, 800, int(lerp(0, 520, eo(pr(lt, 0, .5)))), (226, 210, 178))
    place(b, TL_('樂器行', BLK, 100, NV), 540, 300, back(pr(lt, 0, .35)))
    place(b, pcard('mute', 470), lerp(1500, 540, back(pr(lt, .3, .8))), 770, 1, 4)
    circle_draw(b, 560, 770, 300, 230, eio(pr(lt, 1.4, 2.1)), RED, 10)
    place(b, pill('吸盤弱音器 plunger mute', RED, WH, 38), 540, 1090, back(pr(lt, 1.9, 2.3)))
    return b, ['mute'] if lt > .3 else []


def s8(t):  # 也有人直接去五金行
    lt = t - T[8]; b = bg(NV, t); disc(b, 540, 800, int(lerp(0, 520, eo(pr(lt, 0, .45)))), (34, 48, 88))
    keys = []
    place(b, shop_card('樂器行', 'music shop', trumpet_icon(1, GOLD, True, .32)), lerp(-400, 265, back(pr(lt, 0, .5))), 700, .82, -6)
    place(b, shop_card('五金行', 'hardware store', plunger_icon(1, .5)), lerp(1500, 815, back(pr(lt, .5, 1.0))), 700, .82, 6)
    place(b, TL_('OR', BLK, 90, WH, 4, INK), 540, 700, 1 + .08 * math.sin(lt * 8), 0, eo(pr(lt, .9, 1.2)))
    if lt > 1.9:
        circle_draw(b, 815, 700, 220, 250, eio(pr(lt, 1.9, 2.5)), GOLD, 12)
        place(b, pill('真的馬桶吸盤', GOLD, INK, 42), 815, 1030, back(pr(lt, 2.4, 2.8)), 6)
    return b, keys


def s9(t):  # 下次聽到哇哇叫，想想那個馬桶吸盤
    lt = t - T[9]; b = bg(TEAL, t, CR); sw = math.sin(lt * 2.2) * 5
    disc(b, 540, 720, int(lerp(0, 470, eo(pr(lt, 0, .45)))), (16, 86, 96))
    op = .5 + .5 * math.sin(lt * 7) if lt > .8 else 1
    place(b, trumpet_icon(op, GOLD, True, .9), 470, lerp(-400, 620, back(pr(lt, 0, .5))), 1, -6 + sw)
    place(b, pcard('plunger', 260), 800, lerp(-400, 920, back(pr(lt, .6, 1.1))), 1, 8 - sw)
    reveal(b, script('wah-wah', GOLD, 120), 420, 940, eio(pr(lt, 1.2, 2.2)))
    place(b, pill('你聽過小號發出哇哇聲嗎？留言告訴我', INK, WH, 38), 540, 1130, back(pr(lt, 2.4, 2.8)))
    place(b, TL_('@jazz101tw', SANS, 46, WH), 540, 1250, 1, 0, eo(pr(lt, 3.0, 3.4)))
    return b, (['plunger'] if lt > .6 else [])


SC = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]
if __name__ == '__main__':
    run(globals())
