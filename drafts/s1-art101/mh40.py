"""art101 mh40 名畫實際尺寸 — S1 紙卡版（2026-12-09）
配音沿用 reel-render 成品，T 由 v3 silencedetect 對時。尺寸數字全照 art101_mh40.json（已查證）。
《記憶的堅持》《格爾尼卡》仍有版權：只畫尺寸框，不放畫面。"""
from art101_common import *

ep = json.load(open(os.path.join(HERE, '..', '..', 'tools/reel-render/episodes/art101/art101_mh40.json'), encoding='utf-8'))
TITLE = '名畫實際有多大'
T = [0.0, 5.4, 7.65, 13.3, 18.0, 24.1, 30.6, 38.05, 44.6]; DUR = 49.1
LIGHT = [False, True, False, False, True, False, False, True, False]
CRED = {'40_crowd': 'Julian Lupyan｜Tourists Photographing the Mona Lisa, The Louvre｜CC0',
        '40_mona': 'Leonardo da Vinci｜Mona Lisa（C2RMF）｜公有領域',
        '40_nightwatch': 'Rembrandt｜The Night Watch｜公有領域',
        '40_nwroom': 'Rijksmuseum｜Bezoekers bij de Nachtwacht op zaal｜CC0',
        '40_starry': 'Vincent van Gogh｜The Starry Night（Google Art Project）｜公有領域',
        '36_full': 'Théodore Géricault｜Le Radeau de la Méduse｜公有領域',
        '40_redhat': 'Johannes Vermeer｜Girl with the Red Hat（NGA）｜CC0'}


def img_rect(b, name, x, ybot, w, h, p):
    """把畫貼進尺寸框（等比填滿）。"""
    if p <= 0: return
    im = ph(name); im = ImageOps.fit(im, (max(1, int(w)), max(1, int(h))), Image.LANCZOS)
    hh = int(h * eo(p))
    if hh < 2: return
    b.paste(im.crop((0, int(h) - hh, int(w), int(h))), (int(x - w / 2), int(ybot - hh)))
from PIL import ImageOps


def s0(t):  # 蒙娜麗莎其實只有 77×53
    lt = t; b = bg(IND, t); disc(b, 540, 780, int(480 * back(pr(lt, 0, .45))), DISC[IND])
    keys = []
    if lt < 2.4:
        place(b, pcard('40_crowd', 340), 540, lerp(-400, 640, back(pr(lt, .1, .6))), 1, -3); keys.append('40_crowd')
        place(b, TL_('很大？', BLK, 90, GOLD, 4, INK), 540, 360, back(pr(lt, 1.0, 1.4)))
    else:
        place(b, frame_card('40_mona', 500), 330, lerp(-500, 820, back(pr(lt, 2.4, 2.9))), 1, -4); keys.append('40_mona')
        place(b, TL_('77×53', SER, 130, GOLD), 780, 760, back(pr(lt, 3.0, 3.4)), 4)
        place(b, TL_('公分', SANS, 50, CR), 780, 870, 1, 4, eo(pr(lt, 3.3, 3.6)))
    return b, keys


def s1(t):  # 比 A1 海報還小一點
    lt = t - T[1]; b = bg(CR, t); disc(b, 540, 800, int(lerp(0, 520, eo(pr(lt, 0, .3)))), DISC[CR])
    s = 8.0; yb = 1230
    size_rect(b, 540, yb, 59.4 * s, 84.1 * s, pr(lt, .05, .6), INK, 'A1 海報', dash=True)
    img_rect(b, '40_mona', 540, yb, 53 * s, 77 * s, pr(lt, .5, 1.2))
    size_rect(b, 540, yb, 53 * s, 77 * s, pr(lt, .5, 1.2), RED)
    if lt > 1.2: place(b, pill('蒙娜麗莎 77×53', RED, WH, 36), 540, 1300, back(pr(lt, 1.2, 1.5)))
    return b, (['40_mona'] if lt > .5 else [])


def s2(t):  # 夜巡高 379.5 公分，比天花板還高
    lt = t - T[2]; b = bg(GRN, t); disc(b, 540, 800, int(lerp(0, 520, eo(pr(lt, 0, .4)))), DISC[GRN])
    s = 1.8; yb = 1290; keys = []
    place(b, person_icon(int(170 * s), CR), 85, yb - 170 * s / 2, back(pr(lt, .1, .5)))
    place(b, TL_('170 cm', SANS, 28, CR), 85, yb + 28, 1, 0, eo(pr(lt, .3, .6)))
    img_rect(b, '40_mona', 185, yb, 53 * s, 77 * s, pr(lt, .6, 1.0)); size_rect(b, 185, yb, 53 * s, 77 * s, pr(lt, .6, 1.0), GOLD, '77')
    img_rect(b, '40_nightwatch', 640, yb, 453.5 * s, 379.5 * s, pr(lt, 1.4, 2.8))
    size_rect(b, 640, yb, 453.5 * s, 379.5 * s, pr(lt, 1.4, 2.8), GOLD)
    if lt > 1.4: keys.append('40_nightwatch')
    if lt > 2.8:
        d = ImageDraw.Draw(b); y = yb - 270 * s; q = eo(pr(lt, 2.8, 3.4))
        for k in range(int(30 * q)): d.line((60 + k * 34, y, 78 + k * 34, y), fill=WH, width=6)
        place(b, pill('住家天花板', INK, WH, 32), 190, y - 40, back(pr(lt, 3.2, 3.5)))
        place(b, TL_('379.5', SER, 100, GOLD, 3, INK), 640, yb - 379.5 * s - 60, back(pr(lt, 2.6, 3.0)))
    return b, keys


def s3(t):  # 寬 453.5，掛在阿姆斯特丹國家博物館
    lt = t - T[3]; b = bg(INK, t); disc(b, 540, 760, int(lerp(0, 500, eo(pr(lt, 0, .4)))), DISC[INK])
    keys = []
    place(b, frame_card('40_nightwatch', 420), 540, lerp(-500, 620, back(pr(lt, .1, .6))), 1, -2); keys.append('40_nightwatch')
    arrow(b, 300, 880, 790, 880, eo(pr(lt, .9, 1.5)), GOLD, 10, 30); arrow(b, 790, 880, 300, 880, eo(pr(lt, .9, 1.5)), GOLD, 10, 30)
    place(b, TL_('453.5 公分', SER, 90, GOLD), 540, 960, back(pr(lt, 1.4, 1.8)))
    if lt > 2.3:
        place(b, pcard('40_nwroom', 260), lerp(1500, 760, back(pr(lt, 2.3, 2.8))), 1160, 1, 5); keys.append('40_nwroom')
        place(b, pill('阿姆斯特丹國家博物館', RED, WH, 32), 330, 1200, back(pr(lt, 2.8, 3.1)), -4)
    return b, keys


def s4(t):  # 記憶的堅持 24.1×33，只比 A4 大一點（有版權：只畫框）
    lt = t - T[4]; b = bg(CR, t); disc(b, 540, 800, int(lerp(0, 520, eo(pr(lt, 0, .4)))), DISC[CR])
    s = 18.0; yb = 1230
    size_rect(b, 540, yb, 21 * s, 29.7 * s, pr(lt, .2, .8), INK, 'A4 紙', dash=True)
    size_rect(b, 540, yb, 33 * s, 24.1 * s, pr(lt, 1.2, 2.0), RED, None, fill_a=150)
    if lt > 2.0:
        place(b, TL_('24.1×33', SER, 110, RED), 540, 360, back(pr(lt, 2.0, 2.4)))
        place(b, pill('達利《記憶的堅持》', RED, WH, 38), 540, 1300, back(pr(lt, 2.4, 2.7)))
    return b, []


def s5(t):  # 星夜 73.7×92.1，一個大人張開雙手就抱得住
    lt = t - T[5]; b = bg(IND, t); disc(b, 540, 800, int(lerp(0, 520, eo(pr(lt, 0, .4)))), DISC[IND])
    keys = []
    if lt < 2.6:
        place(b, frame_card('40_starry', 420), 540, lerp(-500, 760, back(pr(lt, .1, .6))), 1, -3); keys.append('40_starry')
        place(b, TL_('73.7×92.1', SER, 110, GOLD), 540, 340, back(pr(lt, .8, 1.2)))
    else:
        s = 4.0; yb = 1290
        place(b, person_icon(int(170 * s), CR, arms=True), 540, yb - 170 * s / 2, back(pr(lt, 3.3, 3.8)))
        img_rect(b, '40_starry', 540, yb - 70 * s, 92.1 * s, 73.7 * s, pr(lt, 2.6, 3.2)); keys.append('40_starry')
        size_rect(b, 540, yb - 70 * s, 92.1 * s, 73.7 * s, pr(lt, 2.6, 3.2), GOLD)
        if lt > 4.0: reveal(b, script('a big hug', GOLD, 96), 540, 330, eio(pr(lt, 4.0, 5.0)))
    return b, keys


def s6(t):  # 梅杜莎之筏 716、格爾尼卡 776.6，都比客廳牆還寬
    lt = t - T[6]; b = bg(RED, t); disc(b, 540, 800, int(lerp(0, 520, eo(pr(lt, 0, .4)))), DISC[RED])
    s = 1.15; keys = []
    img_rect(b, '36_full', 540, 860, 716 * s, 491 * s, pr(lt, .1, 1.0)); size_rect(b, 540, 860, 716 * s, 491 * s, pr(lt, .1, 1.0), GOLD)
    if lt > .1: keys.append('36_full')
    place(b, pill('梅杜莎之筏 716 公分', INK, WH, 34), 540, 255, back(pr(lt, 1.0, 1.3)))
    place(b, person_icon(int(170 * s), CR), 100, 860 - 170 * s / 2, back(pr(lt, 1.2, 1.5)))
    if lt > 2.4:
        size_rect(b, 540, 1300, 776.6 * s, 349.3 * s, pr(lt, 2.4, 3.2), CR, None, fill_a=60)
        place(b, pill('格爾尼卡 776.6 公分', INK, WH, 34), 540, 1120, back(pr(lt, 3.2, 3.5)))
        place(b, person_icon(int(170 * s), CR), 60, 1300 - 170 * s / 2, back(pr(lt, 3.3, 3.6)))
    return b, keys


def s7(t):  # 最小：戴紅帽的女孩 22.8×18
    lt = t - T[7]; b = bg(CR, t); disc(b, 540, 800, int(lerp(0, 520, eo(pr(lt, 0, .4)))), DISC[CR])
    s = 8.0; yb = 1230; keys = []
    size_rect(b, 540, yb, 53 * s, 77 * s, pr(lt, .1, .6), INK, '蒙娜麗莎', dash=True)
    img_rect(b, '40_redhat', 540, yb, 18 * s, 22.8 * s, pr(lt, .8, 1.3)); size_rect(b, 540, yb, 18 * s, 22.8 * s, pr(lt, .8, 1.3), RED)
    if lt > .8: keys.append('40_redhat')
    circle_draw(b, 540, yb - 92, 130, 130, eio(pr(lt, 1.4, 2.0)), RED)
    if lt > 2.2:
        place(b, frame_card('40_redhat', 300), lerp(1400, 850, back(pr(lt, 2.2, 2.7))), 520, 1, 6)
        place(b, TL_('22.8×18', SER, 90, RED), 300, 420, back(pr(lt, 2.6, 3.0)), -3)
    return b, keys


def s8(t):  # 巨幅大畫還是迷你小畫？
    lt = t - T[8]; b = bg(IND, t); disc(b, 540, 820, int(lerp(0, 520, eo(pr(lt, 0, .4)))), DISC[IND])
    vs_cards(b, '巨幅大畫', '迷你小畫', pr(lt, .2, 2.0), 820)
    if lt > 2.2: reveal(b, script('Big or tiny?', CR, 100), 540, 1220, eio(pr(lt, 2.2, 3.2)))
    return b, []


SC = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
if __name__ == '__main__':
    run(globals())
