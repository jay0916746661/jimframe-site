"""art101 mh32 霍爾班《大使》— S1 紙卡版（2026-12-09）
配音沿用 reel-render 成品（v1 配音配樂版、v3 只有人聲版），T 由 v3 silencedetect 對時。
出處：見 tools/reel-render/episodes/art101/art101_mh32.json 與 caption（倫敦國家美術館館藏頁等）。"""
from art101_common import *

ep = json.load(open(os.path.join(HERE, '..', '..', 'tools/reel-render/episodes/art101/art101_mh32.json'), encoding='utf-8'))
TITLE = '霍爾班《大使》｜地上的骷髏'
T = [0.0, 6.55, 9.75, 15.25, 22.3, 27.95, 32.7, 36.5, 40.6]; DUR = 46.0
LIGHT = [False, True, False, False, False, False, True, False, False]
CRED = {'full': 'Hans Holbein the Younger｜The Ambassadors (1533)｜公有領域',
        'blob': 'Hans Holbein the Younger｜The Ambassadors（局部）｜公有領域',
        'self': 'Hans Holbein the Younger｜Self-Portrait（Uffizi）｜公有領域',
        'lute': 'Hans Holbein the Younger｜The Ambassadors, detail of globe, lute, and books｜公有領域',
        'globe': 'Gerhard Emmoser｜Celestial globe with clockwork（MET，同時代天球儀示意）｜CC0',
        'skull': '《大使》局部以程式斜角壓回還原｜示意',
        'cross': 'Hans Holbein the Younger｜The Ambassadors（左上角局部）｜公有領域',
        'ng': 'Ray in Manila｜The National Gallery, Trafalgar Square, London｜CC BY 2.0'}
FACE_L = (560, 300, 640, 640); FACE_R = (3000, 380, 600, 600); SHELF = (1480, 640, 480, 480)


def s0(t):  # 要站到右下角往上斜著看，地上那團才會變骷髏
    lt = t; b = bg(IND, t); disc(b, 540, 780, int(480 * back(pr(lt, 0, .45))), DISC[IND])
    keys = []
    if lt > .15:
        place(b, frame_card('blob', 470), 540, lerp(-500, 760, back(pr(lt, .15, .65))), 1, -4); keys.append('blob')
    q = back(pr(lt, 1.0, 1.4)); sh = math.sin(lt * 60) * 12 * max(0, 1 - pr(lt, 1.4, 1.8))
    place(b, TL_('？', BLK, 260, GOLD, 6, INK), 540 + sh, 340, q, 0, 1 - eo(pr(lt, 4.6, 5.0)))
    if lt > 2.1:
        place(b, icon_eye(WH, 1.0), lerp(1300, 900, back(pr(lt, 2.1, 2.6))), 1160, 1, 18)
        arrow(b, 860, 1120, 560, 820, eo(pr(lt, 2.8, 3.6)), GOLD, 9, 34, dash=22)
        place(b, pill('從右下角斜看', RED, WH, 40), 820, 1280, back(pr(lt, 3.2, 3.6)), 4)
    circle_draw(b, 540, 800, 300, 120, eio(pr(lt, 4.3, 5.0)), RED)
    if lt > 4.6: place(b, script('a hidden skull', CR, 100), 540, 340, 1, 0, eo(pr(lt, 4.6, 5.2)))
    return b, keys


def s1(t):  # 霍爾班 1533《大使》
    lt = t - T[1]; b = bg(CR, t); disc(b, 540, 820, int(lerp(0, 520, eo(pr(lt, 0, .45)))), DISC[CR])
    yr = int(lerp(1500, 1533, eo(pr(lt, .1, 1.0)))); place(b, TL_(str(yr), SER, 190, RED), 540, 330, 1, 0, eo(pr(lt, .05, .25)))
    keys = []
    if lt > .5:
        place(b, pcard('self', 470), lerp(-400, 330, back(pr(lt, .5, 1.0))), 840, 1, -6); keys.append('self')
        place(b, pill('霍爾班', INK, WH, 42), 330, 1130, back(pr(lt, 1.0, 1.3)), -6)
    if lt > 1.5:
        place(b, frame_card('full', 400), lerp(1500, 790, back(pr(lt, 1.5, 2.0))), 820, 1, 5); keys.append('full')
        reveal(b, script('The Ambassadors', IND, 88), 540, 1240, eio(pr(lt, 2.0, 2.9)))
    return b, keys


def s2(t):  # 左邊丹特維爾，右邊塞爾夫
    lt = t - T[2]; b = bg(GRN, t); disc(b, 540, 800, int(lerp(0, 520, eo(pr(lt, 0, .45)))), DISC[GRN])
    a = pr(lt, 1.3, 1.9); s = lerp(1, .55, eio(a))
    place(b, frame_card('full', 620), 540, lerp(lerp(-500, 820, back(pr(lt, 0, .55))), 520, eio(a)), s, lerp(-2, 0, a))
    keys = ['full']
    if lt > 1.6:
        x = lerp(-400, 300, back(pr(lt, 1.6, 2.1))); place(b, pcard('full', 360, crop=FACE_L), x, 900, 1, -6)
        place(b, pill('丹特維爾', RED, WH, 40), x, 1110, back(pr(lt, 2.0, 2.3)), -6)
        place(b, TL_('法國大使', SANS, 34, CR), x, 1185, 1, -6, eo(pr(lt, 2.3, 2.6)))
    if lt > 2.9:
        x = lerp(1500, 780, back(pr(lt, 2.9, 3.4))); place(b, pcard('full', 360, crop=FACE_R), x, 900, 1, 6)
        place(b, pill('塞爾夫', IND, WH, 40), x, 1110, back(pr(lt, 3.3, 3.6)), 6)
        place(b, TL_('主教', SANS, 34, CR), x, 1185, 1, 6, eo(pr(lt, 3.6, 3.9)))
    if lt > 4.0:
        d = ImageDraw.Draw(b); p = eo(pr(lt, 4.0, 4.6))
        d.arc((360, 640, 720, 900), 200, 200 + 140 * p, fill=GOLD, width=8)
        place(b, script('friends', GOLD, 92), 540, 700, 1, 0, eo(pr(lt, 4.3, 4.8)))
    return b, keys


def s3(t):  # 天球儀、地球儀、魯特琴、書
    lt = t - T[3]; b = bg(INK, t); disc(b, 540, 760, int(lerp(0, 500, eo(pr(lt, 0, .4)))), DISC[INK])
    keys = []
    items = [(.3, icon_globe(GOLD, INK, True, .9), 280, 680, '天球儀'),
             (1.6, icon_globe((92, 140, 180), INK, False, .9), 800, 680, '地球儀'),
             (2.9, icon_lute(s=.85), 280, 1110, '魯特琴'),
             (4.1, icon_book(s=1.0), 800, 1110, '書')]
    for k, (t0, ic, x, y, lab) in enumerate(items):
        if lt < t0: continue
        q = back(pr(lt, t0, t0 + .45)); place(b, paper(360, 380), x, y, q, (-4, 4, 5, -5)[k])
        place(b, ic, x, y - 20, q * .9, (-4, 4, 5, -5)[k]); place(b, pill(lab, RED, WH, 36), x, y + 160, back(pr(lt, t0 + .3, t0 + .6)), (-4, 4, 5, -5)[k])
    # 同時插入照片：1.0 起畫中局部（樂器桌），3.4 起同時代天球儀
    if 1.0 < lt < 2.9:
        place(b, frame_card('lute', 230), 540, lerp(-300, 300, back(pr(lt, 1.0, 1.4))), 1, 3); keys.append('lute')
    if 3.3 < lt < 5.2:
        place(b, pcard('globe', 240), lerp(1400, 540, back(pr(lt, 3.3, 3.8))), 300, 1, -3); keys.append('globe')
    if lt > 5.2:
        stamp(b, 540, 890, '最頂尖的知識', pr(lt, 5.2, 5.6), RED, 200)
        reveal(b, script('cutting edge', GOLD, 90), 540, 330, eio(pr(lt, 5.5, 6.4)))
    return b, keys


def s4(t):  # 變形透視的骷髏，斜著壓回去
    lt = t - T[4]; b = bg(RED, t); disc(b, 540, 800, int(lerp(0, 520, eo(pr(lt, 0, .4)))), DISC[RED])
    keys = []
    sq = eio(pr(lt, 2.2, 3.2))
    if lt < 3.3:
        c = frame_card('blob', 470); c = c.resize((max(1, int(c.width * lerp(1, .42, sq))), c.height))
        place(b, c, 540, lerp(-500, 780, back(pr(lt, 0, .5))), 1, lerp(-4, -28, sq)); keys.append('blob')
        place(b, TL_('變形透視', BLK, 96, CR, 4, INK), 540, 360, back(pr(lt, .7, 1.1)), -3, 1 - sq)
        if lt > 1.3:
            arrow(b, 140, 1180, 940, 1180, eo(pr(lt, 1.3, 2.0)), CR, 10, 34)
            arrow(b, 940, 420, 140, 420, eo(pr(lt, 1.5, 2.2)), CR, 10, 34)
    else:
        place(b, pcard('skull', 560), 540, 800, back(pr(lt, 3.2, 3.7)), -4); keys.append('skull')
        circle_draw(b, 540, 780, 330, 300, eio(pr(lt, 3.9, 4.6)), GOLD)
        reveal(b, script('there it is', CR, 100), 540, 340, eio(pr(lt, 4.2, 5.0)))
    return b, keys


def curtain(p, w=360, h=480):
    """布簾示意：綠布右翻，左邊露出一窄條（p 0→1 拉開）。"""
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w - 1, h - 1), fill=(40, 40, 44, 255)); gap = int(70 * p)
    d.line((gap // 2, 60, gap // 2, 360), fill=(200, 200, 200, 255), width=8); d.line((gap // 2 - 26, 120, gap // 2 + 26, 120), fill=(200, 200, 200, 255), width=8)
    d.polygon([(gap, 0), (w, 0), (w, h), (gap + 18, h)], fill=GRN + (255,))
    for k in range(5): d.line((gap + 40 + k * 60, 0, gap + 50 + k * 60, h), fill=(60, 100, 70, 255), width=6)
    return im


def s5(t):  # 左上角綠色布簾後面，藏著十字架
    lt = t - T[5]; b = bg(GRN, t); disc(b, 540, 800, int(lerp(0, 520, eo(pr(lt, 0, .4)))), DISC[GRN])
    place(b, frame_card('full', 640), 600, lerp(-500, 840, back(pr(lt, 0, .5))), 1, 2)
    keys = ['full']
    place(b, TL_('？', BLK, 200, GOLD, 6, INK), 860, 330, back(pr(lt, .4, .8)))
    arrow(b, 860, 470, 330, 540, eo(pr(lt, 1.1, 1.8)), RED, 12, 40)
    if lt > 2.2:
        loupe(b, 'full', (0, 0, 260, 260), 300, 540, 200, pr(lt, 2.2, 2.7))
        place(b, pill('十字架', RED, WH, 42), 300, 790, back(pr(lt, 2.8, 3.1)), -4); keys = ['cross']
    if lt > 3.3: reveal(b, script('a tiny crucifix', CR, 84), 600, 1250, eio(pr(lt, 3.3, 4.3)))
    return b, keys


def s6(t):  # 布簾只拉開一角
    lt = t - T[6]; b = bg(CR, t); disc(b, 540, 820, int(lerp(0, 520, eo(pr(lt, 0, .4)))), DISC[CR])
    place(b, pcard('cross', 620), lerp(-400, 330, back(pr(lt, 0, .5))), 820, 1, -4); keys = ['cross']
    circle_draw(b, 205, 720, 120, 330, eio(pr(lt, 1.0, 1.6)), RED)
    if lt > 1.7:
        place(b, paper(400, 540), lerp(1500, 800, back(pr(lt, 1.7, 2.2))), 800, 1, 5)
        place(b, curtain(eo(pr(lt, 2.2, 3.0))), lerp(1500, 800, back(pr(lt, 1.7, 2.2))), 790, 1, 5)
        place(b, TL_('只拉開一角', BLK, 56, RED), 800, 1120, 1, 5, eo(pr(lt, 2.6, 3.0)))
    return b, keys


def s7(t):  # 最炫耀的一張畫，藏著提醒你會死的東西
    lt = t - T[7]; b = bg(INK, t); disc(b, 540, 800, int(lerp(0, 520, eo(pr(lt, 0, .4)))), DISC[INK])
    place(b, frame_card('full', 560), 540, lerp(-500, 820, back(pr(lt, 0, .5))), lerp(1, .9, eo(pr(lt, 2, 4))), -2)
    keys = ['full']
    stamp(b, 540, 1130, '你也會死', pr(lt, 1.2, 1.6), RED, 220)
    if lt > 2.3: reveal(b, script('memento mori', GOLD, 110), 540, 340, eio(pr(lt, 2.3, 3.4)))
    return b, keys


def s8(t):  # 先看大使還是先找骷髏
    lt = t - T[8]; b = bg(IND, t); disc(b, 540, 820, int(lerp(0, 520, eo(pr(lt, 0, .4)))), DISC[IND])
    keys = []
    place(b, pcard('ng', 300), 540, lerp(-300, 420, back(pr(lt, 0, .5))), 1, -3); keys.append('ng')
    place(b, pill('倫敦國家美術館', RED, WH, 36), 540, 600, back(pr(lt, .5, .8)), -3)
    vs_cards(b, '先看兩位大使', '先找骷髏', pr(lt, 1.2, 3.2), 960)
    if lt > 3.4: reveal(b, script('Which first?', CR, 100), 540, 1240, eio(pr(lt, 3.4, 4.4)))
    return b, keys


SC = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
if __name__ == '__main__':
    run(globals())
