"""爵士101 EP60 鼓手偷懶的真相（Kenny Clarke）— S2 拼貼雜誌風（2026-12-09 爵士第一次 S2）
出處：en.wikipedia.org/wiki/Kenny_Clarke（ride 銅鈸打拍子、大鼓「dropping bombs」、bebop 鼓法；
      「曲子太快腳跟不上」是 Clarke 自己的說法，口白寫「據說」）
配音沿用原片（jz40 EP60.mp3），T＝每句開口前 0.25 秒。12 fps 逐格。"""
from collage_common import *

L = [
    ('有人說，現代爵士鼓的聲音，是一個鼓手偷懶想出來的。', 'Some say the modern jazz drum sound was invented by a drummer cutting corners.', ['偷懶']),
    ('他是鼓手 Kenny Clarke。', 'The drummer was Kenny Clarke.', ['Kenny Clarke']),
    ('以前的爵士鼓手，大多用大鼓一拍一拍踩著節奏。', 'Earlier jazz drummers mostly kept time on the bass drum, beat by beat.', ['大鼓']),
    ('據說有一次曲子太快，腳跟不上，他就改用右手在銅鈸上打拍子。', 'Reportedly, on one tune too fast for his foot, he moved the beat to the cymbal with his right hand.', ['銅鈸']),
    ('這樣一來，節奏變得更輕，也更流動。', 'The time became lighter and more flowing.', ['更輕', '更流動']),
    ('大鼓空了出來，他只在意想不到的地方重重踩一下。', 'With the bass drum freed up, he struck it only at unexpected moments.', ['意想不到']),
    ('樂手們把這種突然的重音，叫做丟炸彈。', 'Musicians called these sudden accents dropping bombs.', ['丟炸彈']),
    ('與其說偷懶，不如說他把整套鼓的分工重新排了一次。', 'It was less about laziness than about reassigning every part of the drum kit.', ['分工']),
    ('四十年代的 bebop 鼓手，幾乎都照這個方法打。', 'Bebop drummers of the 1940s almost all followed this approach.', ['bebop']),
    ('下次聽爵士，注意那個一直叮叮叮的銅鈸，和偶爾一聲的大鼓。', 'Next time you listen, notice the constant ching of the cymbal and the occasional bass-drum bomb.', ['銅鈸', '大鼓']),
]
ep = {'lines': [{'zh': a, 'en': b, 'hl': c} for a, b, c in L]}
SERIES = 'JAZZ101 · DRUM TALK'
T = [0.0, 4.46, 6.68, 11.36, 17.3, 20.6, 25.16, 28.76, 33.56, 37.16]; DUR = 44.27
HEAD = [('LAZY DRUMMER?', '現代爵士鼓，是偷懶來的？', 3, 5), ('KENNY CLARKE', '鼓手', 8, 0),
        ('BOOM BOOM', '以前：大鼓一拍一拍踩', 11, 5), ('TOO FAST!', '腳跟不上，改打銅鈸', 14, 3),
        ('LIGHTER', '變輕，也更流動', 17, 0), ('SURPRISE', '大鼓只偶爾重踩', 21, 2),
        ('DROP BOMBS', '樂手叫它：丟炸彈', 23, 5), ('NEW JOBS', '整套鼓重新分工', 27, 4),
        ('BEBOP 1940s', '四十年代都這樣打', 31, 6), ('LISTEN', '叮叮叮＋偶爾一聲咚', 35, 0)]
CRED = {'clarke': 'W. Punt for Anefo｜Kenny Clarke, Loosdrecht 1971｜CC0｜Wikimedia Commons',
        'kenny64': 'Mallory1180｜Kenny Clarke en 1964｜CC BY-SA 4.0｜Wikimedia Commons',
        'pedal': 'slayer｜Dixon double pedal｜CC BY 2.0｜Wikimedia Commons',
        'cymbal': 'Mikeh0303｜Zildjian Ride｜CC BY 2.5｜Wikimedia Commons',
        'kit': 'Giovanni Decot Galgano｜7-piece drumset｜CC BY-SA 4.0｜Wikimedia Commons',
        'catlett': 'William P. Gottlieb｜Sid Catlett, New York, ca. 1947｜公有領域｜Wikimedia Commons',
        'mintons': "Americasroof｜Minton's Playhouse, 206 W 118th St｜CC BY-SA 3.0｜Wikimedia Commons",
        'monk': "William P. Gottlieb｜Thelonious Monk, Minton's Playhouse, ca. 1947｜公有領域｜Wikimedia Commons"}


def beat_card(lt, t0, ride, kicks, w=820, h=360, seed=1, label_ride='銅鈸', label_kick='大鼓'):
    """自己畫的節奏格（示意）：上排銅鈸、下排大鼓，8 格一小節；隨時間亮到第幾格。"""
    im = Image.new('RGBA', (w, h), WHITE + (255,)); d = ImageDraw.Draw(im); f = font(F_ZHB, 34)
    for k in range(9): d.line((150 + k * (w - 190) / 8, 40, 150 + k * (w - 190) / 8, h - 40), fill=(200, 194, 182), width=2)
    d.text((24, 95), label_ride, font=f, fill=INK); d.text((24, 235), label_kick, font=f, fill=INK)
    now = int(max(0, lt - t0) * 4) % 8
    for k in range(8):
        x = 150 + (k + .5) * (w - 190) / 8
        if k in ride: d.ellipse((x - 16, 104 - 16, x + 16, 104 + 16), fill=BLUE if k == now else INK)
        if k in kicks: d.rectangle((x - 26, 230, x + 26, 282), fill=BLUE if k == now else INK)
    m = torn_mask(w, h, seed, rough=6); out = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0))
    sh = Image.new('L', (w, h), 0); sh.paste(70, (0, 0), m); out.paste((40, 30, 20, 255), (8, 10), sh.filter(ImageFilter.GaussianBlur(4)))
    out.paste(im, (2, 2), m); return out


def flow_card(lt, mode, w=820, h=300, seed=2):
    """自己畫的『重 vs 輕』：mode 0＝一格一格的方塊，1＝流動的線。"""
    im = Image.new('RGBA', (w, h), WHITE + (255,)); d = ImageDraw.Draw(im)
    if mode == 0:
        for k in range(8): d.rectangle((40 + k * 96, 90, 110 + k * 96, 210), fill=INK)
    else:
        pts = [(30 + x, h / 2 + math.sin(x * .025 + lt * 6) * 70 * (.6 + .4 * math.sin(x * .007))) for x in range(0, w - 60, 6)]
        d.line(pts, fill=BLUE, width=12, joint='curve')
    m = torn_mask(w, h, seed, rough=6); out = Image.new('RGBA', (w, h), (0, 0, 0, 0)); out.paste(im, (0, 0), m); return out


def bomb_icon(s=1.0):
    im = Image.new('RGBA', (int(260 * s), int(260 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((20 * s, 60 * s, 220 * s, 250 * s), fill=INK + (255,)); d.rectangle((105 * s, 40 * s, 150 * s, 75 * s), fill=INK + (255,))
    d.line((128 * s, 40 * s, 170 * s, 8 * s), fill=KRAFT + (255,), width=int(8 * s)); d.ellipse((70 * s, 100 * s, 100 * s, 130 * s), fill=WHITE + (200,))
    return im


def p0(p):
    p.put(1, cutout('clarke', 'clarke', 520, seed=2), 400, 800, -5, .15, 'clarke')
    p.put(2, ransom('?', 230, 40, 0)[0], 840, 600, 8, .8)
    p.put(3, sticker('有人說…', font(F_ZHB, 44), 44, YEL, seed=5), 820, 980, 6, 1.6)
    p.mark_circle(400, 700, 230, 190, 2.6, .6)
    p.put(4, sticker('LAZY?', font(F_ARCH, 70), 70, BLUE, WHITE, seed=6), 760, 1200, -4, 3.3)


def p1(p):
    p.put(1, cutout('kenny64', 'kenny64', 600, seed=6, tone='col'), 540, 820, -3, .15, 'kenny64')
    p.put(2, tape(180, 52, 9), 540, 455, -8, .15)
    p.put(3, sticker('DRUMMER', font(F_MONO, 46), 46, WHITE, seed=10), 790, 1180, 5, 1.0)


def p2(p):
    p.put(1, cutout('pedal', 'pedal', 460, seed=12), 300, 680, -6, .15, 'pedal')
    p.put(2, sticker('大鼓踏板', font(F_ZHB, 40), 40, YEL, seed=13), 300, 900, -4, .6)
    p.put(3, beat_card(p.lt, 1.6, [], [0, 2, 4, 6], seed=14), 560, 1150, 2, 1.2)
    p.put(4, sticker('咚 咚 咚 咚', font(F_ZH, 50), 50, WHITE, seed=15), 790, 640, 7, 2.4)


def p3(p):
    p.put(1, sticker('腳', font(F_ZH, 120), 120, WHITE, seed=21), 280, 640, -6, .15)
    p.stamp('跟不上', 300, 830, 1.2, -10, BLUE, 80)
    p.mark_arrow(420, 700, 640, 700, 2.4, .5)
    p.put(2, cutout('cymbal', 'cymbal', 420, seed=22, circle=True), 790, 700, 4, 2.8, 'cymbal')
    p.put(3, sticker('右手＋銅鈸', font(F_ZHB, 44), 44, YEL, seed=23), 790, 960, 5, 3.6)
    p.put(4, beat_card(p.lt, 4.2, list(range(8)), [], seed=24), 540, 1200, -2, 4.2)


def p4(p):
    p.put(1, flow_card(p.lt, 0, seed=31), 540, 650, -3, .15)
    p.put(2, sticker('BEFORE', font(F_MONO, 40), 40, NEWS, seed=32), 200, 520, -6, .3)
    p.put(3, flow_card(p.lt, 1, seed=33), 540, 1050, 2, 1.2)
    p.put(4, sticker('AFTER', font(F_MONO, 40), 40, YEL, seed=34), 880, 900, 6, 1.4)


def p5(p):
    p.put(1, beat_card(p.lt, .3, list(range(8)), [3, 7] if p.lt < 2.6 else [3], seed=41, w=860, h=380), 540, 760, -2, .15)
    p.mark_circle(700, 800, 90, 80, 2.4, .5)
    p.put(2, sticker('意想不到的地方', font(F_ZHB, 46), 46, YEL, seed=42), 540, 1110, 3, 3.0)
    p.put(3, cutout('pedal2', 'pedal', 280, seed=43, circle=True, tone='blue'), 860, 1210, 9, 3.6, 'pedal')


def p6(p):
    p.put(1, bomb_icon(1.3), 400, 760, -10, .2)
    p.put(2, sticker('dropping\nbombs', font(F_ARCH, 62), 62, BLUE, WHITE, seed=52), 780, 640, 6, 1.0)
    st = min(3, int(max(0, p.lt - 1.8) / .2)) if p.lt > 1.8 else 0
    for k in range(st): p.put(10 + k, sticker('BOOM!', font(F_ANTON, 60 + k * 16), 60 + k * 16, YEL, seed=53 + k), 760 - k * 60, 930 + k * 110, -8 + k * 9, 1.8 + k * .2)
    p.stamp('重音', 300, 1150, 3.0, -8, BLUE, 100)


def p7(p):
    p.put(1, cutout('kit', 'kit', 760, seed=61), 540, 760, -2, .15, 'kit')
    p.put(2, sticker('銅鈸＝打拍子', font(F_ZHB, 40), 40, YEL, seed=62), 300, 540, -6, 1.0)
    p.mark_arrow(330, 600, 420, 660, 1.3, .4)
    p.put(3, sticker('大鼓＝重音', font(F_ZHB, 40), 40, WHITE, seed=63), 790, 1060, 5, 1.8)
    p.mark_arrow(760, 1000, 640, 900, 2.1, .4)
    p.stamp('不是偷懶', 540, 1250, 3.2, -6, BLUE, 80)


def p8(p):
    p.put(1, cutout('catlett', 'catlett', 470, seed=71), 320, 720, -5, .15, 'catlett')
    p.put(2, sticker('1947 · NEW YORK', font(F_MONO, 34), 34, NEWS, seed=72), 330, 1000, -3, .7)
    p.put(3, cutout('monk', 'monk', 380, seed=73), 790, 760, 6, 1.3, 'monk')
    p.put(4, cutout('mintons', 'mintons', 300, seed=74, tone='col'), 780, 1130, -4, 2.2, 'mintons')
    p.put(5, sticker("Minton's Playhouse", font(F_MONO, 32), 32, WHITE, seed=75), 760, 1290, 3, 2.6)


def p9(p):
    p.put(1, cutout('cymbal2', 'cymbal', 380, seed=81, circle=True, tone='col'), 330, 700, -6, .15, 'cymbal')
    p.put(2, sticker('叮 叮 叮', font(F_ZH, 60), 60, YEL, seed=82), 330, 940, -4, .8)
    p.put(3, cutout('pedal3', 'pedal', 330, seed=83, tone='col'), 790, 760, 6, 1.6, 'pedal')
    p.put(4, sticker('偶爾一聲 咚！', font(F_ZH, 50), 50, WHITE, seed=84), 790, 980, 5, 2.4)
    p.put(5, sticker('你聽爵士時會注意鼓手嗎？留言', font(F_ZHB, 40), 40, BLUE, WHITE, seed=85), 540, 1170, -2, 3.6)
    p.put(6, sticker('@jazz101tw', font(F_MONO, 40), 40, WHITE, seed=86), 540, 1290, 2, 4.4)


PAGES = [p0, p1, p2, p3, p4, p5, p6, p7, p8, p9]
if __name__ == '__main__':
    run(globals())
