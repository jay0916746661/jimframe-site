"""咖啡101 EP173〈蛋咖啡〉S1 紙卡故事動畫（11 場）
原配音：~/render-coffee-jazz/in/咖啡101/EP173.mp3（55.41s）
原對時：ep173_align.json（沿用 tools/video-engine/coffee101/episodes/EP173/align.json，55.66s）
規則檢查：所有數字（80年、1946）、地名（越南、河內）、人名職稱（阮文講、飯店調酒師）皆嚴格來自口白；
不寫店名、不用網路照片、不用 logo。
"""
import os, sys, math, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cf_common import *

ALIGN = json.load(open(os.path.join(HERE, 'ep173_align.json'), encoding='utf-8'))
T = [float(x) for x in ALIGN['sst']]
DUR = float(ALIGN['dur'])
TITLE = 'EP173 蛋咖啡'

# 27 段 clauses（時間與中文 100% 沿用 align.json，配簡潔英文副字幕與重點詞高亮）
_EN_HL = [
    ('Whipped raw egg yolk on hot coffee — would you drink it?', ['生蛋黃', '熱咖啡']),
    ('This Vietnamese "egg coffee" has been famous for 80 years,', ['越南', '八十年', '蛋咖啡']),
    ('and tastes just like liquid tiramisu!', ['液態的提拉米蘇']),
    ('Anyone who has visited Hanoi, Vietnam', ['越南河內']),
    ('has surely heard of this special "egg coffee".', ['蛋咖啡']),
    ('When people hear there is raw egg yolk inside,', ['生蛋黃']),
    ('their first reaction is: "Won\'t it taste fishy?"', ['不會很腥嗎']),
    ('Not at all!', ['完全不會']),
    ('It\'s made by taking egg yolk,', ['蛋黃']),
    ('condensed milk, and a bit of sugar,', ['煉乳', '一點糖']),
    ('whipping them at high speed into a rich creamy foam,', ['高速打發', '奶蓋狀']),
    ('then pouring it over hot, bold Vietnamese coffee.', ['熱越南咖啡']),
    ('There is no fishy taste at all —', ['沒有蛋腥味']),
    ('instead, it tastes like melted custard,', ['卡士達醬']),
    ('or liquid tiramisu.', ['液態的提拉米蘇']),
    ('The birth of this drink', ['誕生']),
    ('actually came from a crisis.', ['一場危機']),
    ('Around the year 1946,', ['1946年']),
    ('war in Hanoi caused a severe shortage of fresh milk.', ['河內', '鮮奶嚴重短缺']),
    ('A hotel bartender named Nguyen Van Giang', ['阮文講', '飯店調酒師']),
    ('cleverly used whipped egg yolk to replace fresh milk.', ['蛋黃取代鮮奶']),
    ('To everyone\'s surprise, it became an instant hit,', ['一炮而紅']),
    ('and he later opened his own coffee shop,', ['自己的咖啡店']),
    ('passing the recipe down to today.', ['流傳到現在']),
    ('Next time you visit Vietnam,', ['越南']),
    ('would you dare to try this "egg coffee"?', ['蛋咖啡']),
    ('Tell me in the comments!', ['留言告訴我']),
]

CLAUSES = [
    dict(zh=c['t'], en=_EN_HL[idx][0], hl=_EN_HL[idx][1], st=float(c['st']))
    for idx, c in enumerate(ALIGN['clauses'])
]

# 每場底色與淺/深標記（相鄰必不同）
LIGHT = [False, True, False, False, True, False, True, False, False, True, False]
TRANS = ['circle', 'circle', 'wipe_r', 'split', 'circle', 'wipe_up', 'wipe_r', 'split', 'circle', 'wipe_r', 'circle']

# 預先快取靜態紙卡（加快渲染速度）
_CARD_YOLK = ingredient_card('蛋黃', 'Egg Yolk', 'yolk')
_CARD_MILK = ingredient_card('煉乳', 'Condensed Milk', 'milk')
_CARD_SUGAR = ingredient_card('一點糖', 'A Little Sugar', 'sugar')
_CARD_BARTENDER = bartender_card(1.0)
_CARD_CUSTARD = dessert_card('custard', 1.0)
_CARD_TIRAMISU = dessert_card('tiramisu', 1.0)


# ── 11 個 S1 場景 ──
def s0(t):
    """0.00–3.81: 把生蛋黃打發後鋪在熱咖啡上，你敢喝嗎？"""
    lt = t - T[0]
    b = coffee_bg(ESPRESSO, t, seed=10)
    disc(b, 540, 770, int(lerp(0, 490, eo(pr(lt, 0, 0.5)))), DISC_COL[ESPRESSO])

    # 主紙卡：蛋咖啡杯（奶泡隨時間長高）
    cup_im = egg_coffee_cup(foam_p=pr(lt, 0.35, 1.85), pour_p=pr(lt, 0.25, 1.35), steam_t=t, scale=1.08, dark_cup=False)
    cup_card = card_frame(cup_im, pad=16)
    cx = lerp(-420, 475, back(pr(lt, 0.05, 0.65)))
    place(b, cup_card, cx, 780, 1.0, -4 + math.sin(t * 2.0) * 1.2)

    # 右上輔助小卡：生蛋黃碗（1.0s 切入）
    if lt > 0.95:
        p2 = back(pr(lt, 0.95, 1.55))
        place(b, _CARD_YOLK, lerp(1360, 815, p2), 515, 0.88, 7)

    # 書寫體標題（1.75s 寫出）
    reveal(b, script('Egg Coffee', YOLK, 118), 540, 310, eio(pr(lt, 1.75, 2.75)))

    # 2.65s 紅磚印章蓋下＋微震
    sh = math.sin(lt * 70) * 10 * max(0, 1 - pr(lt, 2.75, 3.15)) if lt > 2.75 else 0
    stamp(b, 690 + sh, 1120, '你敢喝嗎？', pr(lt, 2.65, 3.05), col=TERRACOTTA, size=150, angle=-6)
    return b


def s1(t):
    """3.81–9.51: 這杯在越南紅了八十年的「蛋咖啡」，喝起來竟然像液態的提拉米蘇！"""
    lt = t - T[1]
    b = coffee_bg(FOAM, t, seed=11)
    disc(b, 540, 790, int(lerp(0, 500, eo(pr(lt, 0, 0.45)))), DISC_COL[FOAM])

    # 上方大數字滾動：0 → 80年
    num_roll(b, 0, 80, pr(lt, 0.1, 1.35), 540, 315, TERRACOTTA, size=180, suffix='年')
    if lt > 0.9:
        place(b, pill('越南經典', ESPRESSO, CREAM, 36), 540, 445, back(pr(lt, 0.9, 1.35)))

    # 左側越南地圖卡（1.1s 滑入）
    vm = vietnam_map_card(p=pr(lt, 1.3, 2.8), show_hanoi=True, w=420, h=540)
    place(b, vm, lerp(-380, 320, back(pr(lt, 1.05, 1.75))), 880, 0.95, -5)

    # 右側液態提拉米蘇紙卡（2.9s 切入，對準 6.81s clause）
    if lt > 2.85:
        p_ti = back(pr(lt, 2.85, 3.5))
        place(b, _CARD_TIRAMISU, lerp(1420, 745, p_ti), 900, 0.98, 5)

    # 4.2s 書寫體＋手繪圈
    reveal(b, script('Liquid Tiramisu', ESPRESSO, 88), 540, 1235, eio(pr(lt, 4.0, 5.0)))
    circle_draw(b, 745, 900, 235, 245, pr(lt, 4.5, 5.3), col=TERRACOTTA, w=9)
    return b


def s2(t):
    """9.51–13.71: 去過越南河內的人，一定聽過這杯超特別的「蛋咖啡」。"""
    lt = t - T[2]
    b = coffee_bg(CARAMEL, t, seed=12)
    disc(b, 540, 780, int(lerp(0, 500, eo(pr(lt, 0, 0.45)))), DISC_COL[CARAMEL])

    # 越南地圖大卡居中微偏左，河內脈衝紅點
    vm = vietnam_map_card(p=pr(lt, 0.2, 2.4), show_hanoi=True, w=470, h=600)
    mx = lerp(540, 355, eio(pr(lt, 1.35, 2.05)))
    place(b, vm, mx, 815, lerp(0.5, 1.0, back(pr(lt, 0.05, 0.6))), -4)

    # 1.45s（對準 10.95s clause）蛋咖啡杯紙卡從右滑入
    if lt > 1.35:
        cup_im = egg_coffee_cup(foam_p=1.0, steam_t=t, scale=0.95)
        cup_card = card_frame(cup_im, pad=14)
        place(b, cup_card, lerp(1420, 745, back(pr(lt, 1.35, 2.05))), 835, 0.96, 5)

    # 書寫體與重點膠囊
    reveal(b, script('Hanoi, Vietnam', CREAM, 108), 540, 305, eio(pr(lt, 0.55, 1.65)))
    if lt > 2.55:
        place(b, pill('超特別的「蛋咖啡」', ESPRESSO, YOLK, 42), 540, 1225, back(pr(lt, 2.55, 3.1)))
    return b


def s3(t):
    """13.71–18.09: 很多人一聽到裡面有生蛋黃，第一反應都是「不會很腥嗎？」"""
    lt = t - T[3]
    b = coffee_bg(TERRACOTTA, t, seed=13)
    disc(b, 540, 760, int(lerp(0, 490, eo(pr(lt, 0, 0.45)))), DISC_COL[TERRACOTTA])

    # 生蛋黃碗紙卡自上方掉入回彈
    bowl = yolk_bowl_card(whip_p=0.0, t=t)
    place(b, bowl, 540, lerp(-360, 680, back(pr(lt, 0.05, 0.65))), 1.05, -3)

    # 0.9s 生蛋黃標籤
    if lt > 0.85:
        place(b, pill('裡面有生蛋黃', ESPRESSO, YOLK, 44), 540, 315, back(pr(lt, 0.85, 1.35)))

    # 2.0s（對準 15.75s clause）大疑問紙卡彈出震動
    if lt > 1.95:
        p_q = back(pr(lt, 1.95, 2.5))
        sh = math.sin(lt * 55) * 8 * max(0, 1 - pr(lt, 2.2, 2.8)) if lt > 2.2 else 0
        q_card = paper(740, 210, col=CREAM, rad=26)
        place(b, q_card, 540 + sh, 1090, p_q, 2)
        place(b, TL_('「不會很腥嗎？」', BLK, 72, TERRACOTTA), 540 + sh, 1090, p_q, 2)

    # 3.1s 手繪金圈圈起蛋黃碗
    circle_draw(b, 540, 690, 290, 225, pr(lt, 3.05, 3.85), col=YOLK, w=10)
    return b


def s4(t):
    """18.09–19.53: 其實完全不會！"""
    lt = t - T[4]
    b = coffee_bg(FOAM, t, seed=14)
    disc(b, 540, 780, int(lerp(0, 520, eo(pr(lt, 0, 0.35)))), DISC_COL[FOAM])

    # 背景「蛋腥味？」被紅線瞬間劃掉
    place(b, TL_('蛋腥味？', BLK, 118, (165, 148, 132)), 540, 580, 1.0, -3)
    strike_line(b, 260, 620, 820, 540, pr(lt, 0.05, 0.32), col=TERRACOTTA, w=20)

    # 0.32s 超大印章重擊蓋下＋震動
    sh = math.sin(lt * 80) * 14 * max(0, 1 - pr(lt, 0.45, 0.85)) if lt > 0.45 else 0
    stamp(b, 540 + sh, 840, '完全不會！', pr(lt, 0.25, 0.6), col=ESPRESSO, size=220, angle=-5)

    # 0.75s 書寫體滑出
    reveal(b, script('Not at all!', TERRACOTTA, 116), 540, 1120, eio(pr(lt, 0.65, 1.3)))
    return b


def s5(t):
    """19.53–27.63: 它的做法是把蛋黃、煉乳跟一點糖，高速打發成綿密濃稠的奶蓋狀，再倒在濃郁的熱越南咖啡上。"""
    lt = t - T[5]
    b = coffee_bg(ESPRESSO, t, seed=15)
    disc(b, 540, 790, int(lerp(0, 510, eo(pr(lt, 0, 0.45)))), DISC_COL[ESPRESSO])

    # 階段一（0.0–3.2s）：三種食材依序進場（對準 19.53, 21.39）
    # 階段二（3.2–5.7s）：三卡往上收，碗＋打蛋器高速打發（對準 22.71）
    # 階段三（5.7–8.1s）：淋在熱越南咖啡上（對準 25.29）
    if lt < 5.75:
        shrink = 1.0 - 0.36 * eio(pr(lt, 3.0, 3.65))
        row_y = lerp(690, 375, eio(pr(lt, 3.0, 3.65)))
        place(b, _CARD_YOLK, lerp(-280, 215, back(pr(lt, 0.05, 0.6))), row_y, shrink, -4)
        if lt > 1.7:
            place(b, _CARD_MILK, lerp(540, 540, 1), lerp(-320, row_y, back(pr(lt, 1.7, 2.25))), shrink, 1)
        if lt > 2.2:
            place(b, _CARD_SUGAR, lerp(1360, 865, back(pr(lt, 2.2, 2.75))), row_y, shrink, 4)

        if lt < 3.0:
            reveal(b, script('Three Ingredients', YOLK, 96), 540, 300, eio(pr(lt, 0.4, 1.5)))
            if lt > 1.0:
                place(b, TL_('+', BLK, 64, YOLK), 378, 690, back(pr(lt, 1.75, 2.15)))
                place(b, TL_('+', BLK, 64, YOLK), 702, 690, back(pr(lt, 2.25, 2.65)))

        # 階段二：碗＋打蛋器高速攪拌
        if lt > 3.15:
            p_whip = pr(lt, 3.45, 5.45)
            bowl = yolk_bowl_card(whip_p=p_whip, t=t)
            place(b, bowl, 470, lerp(1500, 930, back(pr(lt, 3.15, 3.75))), 1.02, -2)
            wh = whisk_icon(t=t, spin=1.0 if lt < 5.5 else 0.0, scale=0.92)
            place(b, wh, lerp(1350, 745, back(pr(lt, 3.3, 3.85))), 810 + math.sin(t * 28) * 14, 1.0, 18)
            if lt > 4.2:
                place(b, pill('高速打發成奶蓋', YOLK, ESPRESSO, 40), 540, 1240, back(pr(lt, 4.2, 4.7)))
    else:
        # 階段三（5.75–8.1s）：淋在濃郁熱越南咖啡上
        lt3 = lt - 5.75
        reveal(b, script('Hot Vietnamese Coffee', YOLK, 88), 540, 300, eio(pr(lt3, 0.1, 1.1)))
        cup_im = egg_coffee_cup(foam_p=pr(lt3, 0.15, 1.65), pour_p=pr(lt3, 0.05, 1.25), steam_t=t, scale=1.22)
        cup_card = card_frame(cup_im, pad=18)
        place(b, cup_card, 540, lerp(1420, 815, back(pr(lt3, 0.0, 0.55))), 1.0, -2)
        if lt3 > 1.1:
            place(b, pill('濃郁熱咖啡 ＋ 綿密奶蓋', TERRACOTTA, WH, 38), 540, 1235, back(pr(lt3, 1.1, 1.6)))
    return b


def s6(t):
    """27.63–33.39: 喝起來不但沒有蛋腥味，反而像極了融化的卡士達醬，或是液態的提拉米蘇。"""
    lt = t - T[6]
    b = coffee_bg(FOAM, t, seed=16)
    disc(b, 540, 800, int(lerp(0, 500, eo(pr(lt, 0, 0.45)))), DISC_COL[FOAM])

    # 頂部重點膠囊
    place(b, pill('✓ 沒有蛋腥味', ESPRESSO, YOLK, 44), 540, 310, back(pr(lt, 0.1, 0.55)))

    # 1.65s（對準 29.43s clause）融化卡士達醬紙卡自左滑入
    if lt > 1.5:
        place(b, _CARD_CUSTARD, lerp(-380, 315, back(pr(lt, 1.5, 2.15))), 795, 0.96, -5)

    # 3.9s（對準 31.71s clause）液態提拉米蘇紙卡自右滑入並排
    if lt > 3.8:
        place(b, _CARD_TIRAMISU, lerp(1420, 765, back(pr(lt, 3.8, 4.45))), 825, 0.96, 5)
        place(b, pill('OR', TERRACOTTA, WH, 36), 540, 810, back(pr(lt, 4.15, 4.55)))
    elif lt <= 1.5:
        # 0–1.5s 先讓蛋咖啡杯微晃登場不留空
        cup_im = egg_coffee_cup(foam_p=1.0, steam_t=t, scale=1.02)
        place(b, card_frame(cup_im, pad=14), 540, lerp(1380, 810, back(pr(lt, 0.05, 0.6))), 1.0, -2)

    # 4.5s 書寫體滑出
    reveal(b, script('Custard & Tiramisu', TERRACOTTA, 92), 540, 1205, eio(pr(lt, 4.35, 5.4)))
    return b


def s7(t):
    """33.39–36.45: 這杯飲料的誕生，其實是因為一場危機。"""
    lt = t - T[7]
    b = coffee_bg(TERRACOTTA, t, seed=17)
    disc(b, 540, 770, int(lerp(0, 480, eo(pr(lt, 0, 0.45)))), DISC_COL[TERRACOTTA])

    # 蛋咖啡杯紙卡從左進場
    cup_im = egg_coffee_cup(foam_p=1.0, steam_t=t, scale=0.98)
    place(b, card_frame(cup_im, pad=14), lerp(-380, 540, back(pr(lt, 0.05, 0.6))), 720, 0.96, -4)

    # 1.2s（對準 34.65s clause）「一場危機」深墨印章蓋下＋震動
    sh = math.sin(lt * 75) * 14 * max(0, 1 - pr(lt, 1.35, 1.75)) if lt > 1.35 else 0
    stamp(b, 540 + sh, 955, '一場危機', pr(lt, 1.2, 1.55), col=ESPRESSO, size=200, angle=-6)

    # 1.85s 書寫體寫出
    reveal(b, script('Born from a Crisis', YOLK, 96), 540, 1205, eio(pr(lt, 1.85, 2.85)))
    return b


def s8(t):
    """36.45–43.89: 西元1946年左右，河內當地因為戰爭導致鮮奶嚴重短缺，一位名叫阮文講的飯店調酒師，"""
    lt = t - T[8]
    b = coffee_bg(ROAST, t, seed=18)
    disc(b, 540, 780, int(lerp(0, 510, eo(pr(lt, 0, 0.45)))), DISC_COL[ROAST])

    if lt < 4.95:
        # 階段一（0.0–1.75s）：1946 日曆居中滾動
        # 階段二（1.75–4.95s）：日曆縮移左側，右側鮮奶瓶劃叉進場
        cal = calendar_1946_card(p=pr(lt, 0.15, 1.45))
        cx = lerp(540, 315, eio(pr(lt, 1.75, 2.35)))
        sc = lerp(1.0, 0.78, eio(pr(lt, 1.75, 2.35)))
        place(b, cal, cx, lerp(-360, 770, back(pr(lt, 0.05, 0.6))), sc, -4)

        if lt > 1.75:
            mk = milk_shortage_card(strike_p=pr(lt, 2.35, 3.35))
            place(b, mk, lerp(1420, 765, back(pr(lt, 1.75, 2.4))), 800, 0.96, 5)
            reveal(b, script('Hanoi, 1946', YOLK, 104), 540, 310, eio(pr(lt, 2.1, 3.3)))
            if lt > 3.4:
                place(b, pill('戰爭導致鮮奶短缺', TERRACOTTA, WH, 38), 540, 1215, back(pr(lt, 3.4, 3.9)))
    else:
        # 階段三（4.95–7.44s，對準 41.49s clause）：阮文講｜飯店調酒師名牌紙卡
        lt3 = lt - 4.95
        reveal(b, script('Hotel Bartender', YOLK, 102), 540, 320, eio(pr(lt3, 0.1, 1.2)))
        place(b, _CARD_BARTENDER, lerp(1420, 540, back(pr(lt3, 0.0, 0.58))), 780, 1.06, -2)
        circle_draw(b, 635, 725, 155, 86, pr(lt3, 0.95, 1.75), col=TERRACOTTA, w=9)
        if lt3 > 1.3:
            place(b, pill('靈機一動的關鍵人物', ESPRESSO, YOLK, 38), 540, 1185, back(pr(lt3, 1.3, 1.8)))
    return b


def s9(t):
    """43.89–51.03: 靈機一動用打發的蛋黃取代鮮奶，沒想到一炮而紅，後來還開了自己的咖啡店，流傳到現在。"""
    lt = t - T[9]
    b = coffee_bg(FOAM, t, seed=19)
    disc(b, 540, 790, int(lerp(0, 500, eo(pr(lt, 0, 0.45)))), DISC_COL[FOAM])

    if lt < 4.15:
        # 0.0–2.8s：鮮奶（劃叉）→ 打發蛋黃取代
        mk = milk_shortage_card(strike_p=1.0)
        place(b, mk, lerp(-360, 290, back(pr(lt, 0.05, 0.6))), 760, 0.84, -5)
        place(b, TL_('→', BLK, 110, TERRACOTTA), 540, 760, back(pr(lt, 0.65, 1.05)))
        bowl = yolk_bowl_card(whip_p=pr(lt, 0.85, 2.2), t=t)
        place(b, bowl, lerp(1420, 785, back(pr(lt, 0.75, 1.35))), 760, 0.82, 5)
        place(b, pill('用打發蛋黃取代鮮奶', ESPRESSO, YOLK, 40), 540, 325, back(pr(lt, 0.25, 0.7)))

        # 2.8s（對準 46.71s clause）「一炮而紅」印章蓋下＋微震
        sh = math.sin(lt * 70) * 12 * max(0, 1 - pr(lt, 2.95, 3.35)) if lt > 2.95 else 0
        stamp(b, 540 + sh, 1125, '一炮而紅！', pr(lt, 2.8, 3.15), col=TERRACOTTA, size=185, angle=-5)
    else:
        # 4.15–7.14s（對準 48.15s & 49.95s clauses）：開了自己的咖啡店、流傳到現在
        lt2 = lt - 4.15
        shop = cafe_shop_card(p=pr(lt2, 0.05, 1.15))
        place(b, shop, lerp(-420, 540, back(pr(lt2, 0.0, 0.55))), 725, 1.06, -2)
        reveal(b, script('Still Beloved Today', TERRACOTTA, 96), 540, 315, eio(pr(lt2, 0.8, 2.0)))
        if lt2 > 1.65:
            place(b, pill('流傳到現在的經典', ESPRESSO, CREAM, 40), 540, 1175, back(pr(lt2, 1.65, 2.15)))
    return b


def s10(t):
    """51.03–55.66: 下次去越南，你敢不敢挑戰這杯「蛋咖啡」？留言告訴我！"""
    lt = t - T[10]
    b = coffee_bg(CARAMEL, t, seed=20)
    disc(b, 540, 790, int(lerp(0, 510, eo(pr(lt, 0, 0.45)))), DISC_COL[CARAMEL])

    # 兩張紙卡左右進場並輕微擺動
    sway = math.sin(lt * 3.4) * 3.2
    cup_im = egg_coffee_cup(foam_p=1.0, steam_t=t, scale=0.88)
    place(b, card_frame(cup_im, pad=12), lerp(-360, 315, back(pr(lt, 0.05, 0.65))), 750, 0.94, -6 + sway)
    vm = vietnam_map_card(p=1.0, show_hanoi=True, w=380, h=480)
    place(b, vm, lerp(1420, 765, back(pr(lt, 0.15, 0.75))), 750, 0.94, 6 - sway)

    # 上方書寫體
    reveal(b, script('Dare to Try?', CREAM, 114), 540, 310, eio(pr(lt, 0.45, 1.65)))

    # 互動選項膠囊
    if lt > 1.55:
        place(b, pill('敢挑戰！', ESPRESSO, YOLK, 44), 315, 1115, back(pr(lt, 1.55, 2.05)))
        place(b, pill('VS', TERRACOTTA, WH, 34), 540, 1115, back(pr(lt, 1.75, 2.15)))
        place(b, pill('先不要…', CREAM, ESPRESSO, 44), 765, 1115, back(pr(lt, 1.9, 2.35)))

    # 3.1s（對準 54.33s clause）留言膠囊
    if lt > 3.1:
        place(b, pill('留言告訴我！', TERRACOTTA, WH, 42), 540, 1250, back(pr(lt, 3.1, 3.55)))
    return b


SC = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]

if __name__ == '__main__':
    run_episode(globals())
