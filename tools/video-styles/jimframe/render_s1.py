"""S1 紙卡故事動畫（Paper-Card Story）：平塗色底、紙卡彈入、書寫體揭露、每 1–1.5 秒一個動作、滑順 30fps。"""
import math
import random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from common import (
    W, H, FPS, DUR, N_FRAMES, SR, BEATS,
    FONT_ZH_SANS, FONT_ZH_SERIF, FONT_SCRIPT, FONT_SERIF_ITALIC, FONT_COURIER,
    get_font, cl, prog, eo, eio, back, lerp, wrap_zh,
    lp1, env_ad, write_wav, encode_video,
)
from illustrations import (
    draw_shutter_lens, draw_water_splash, draw_runner,
    draw_car_trails, draw_silky_water, draw_handheld_shake,
)

# S1 身分證色票
INDIGO = (27, 37, 86)
CREAM = (239, 228, 204)
INK = (18, 18, 20)
VERM = (168, 40, 30)
GREEN = (31, 59, 45)
GOLD = (214, 172, 104)
WHITE = (255, 255, 255)
PAPER_EDGE = (244, 236, 218)

SCENE_LIGHT = [False, True, False, False, False, True]


def _make_paper_card(img, margin=18):
    """將示意圖包成 S1 米色紙邊＋柔陰影卡片。"""
    w, h = img.size
    c = Image.new("RGBA", (w + 2 * margin, h + 2 * margin), PAPER_EDGE + (255,))
    c.paste(img.convert("RGBA"), (margin, margin))
    sh = Image.new("RGBA", (c.width + 72, c.height + 72), (0, 0, 0, 0))
    m = Image.new("L", (c.width, c.height), 145)
    sh.paste((0, 0, 0, 255), (36, 48), m)
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    sh.alpha_composite(c, (36, 36))
    return sh


def _place(base, layer, cx, cy, scale=1.0, rot=0.0, alpha=1.0):
    if scale <= 0.01 or alpha <= 0.01:
        return
    im = layer
    if abs(scale - 1.0) > 1e-3:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BILINEAR)
    if abs(rot) > 0.05:
        im = im.rotate(rot, Image.BILINEAR, expand=True)
    if alpha < 0.999:
        a = im.getchannel("A").point(lambda v: int(v * alpha))
        im = im.copy()
        im.putalpha(a)
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


_TL_CACHE = {}

def _text_layer(txt, font_spec, size, fill, stroke=0, sfill=(0, 0, 0)):
    key = (txt, font_spec, size, fill, stroke, sfill)
    if key not in _TL_CACHE:
        f = get_font(font_spec, size)
        b = f.getbbox(txt, stroke_width=stroke)
        im = Image.new("RGBA", (b[2] - b[0] + 24, b[3] - b[1] + 24), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((12 - b[0], 12 - b[1]), txt, font=f, fill=fill, stroke_width=stroke, stroke_fill=sfill)
        _TL_CACHE[key] = im
    return _TL_CACHE[key]


def _reveal_script(base, layer, cx, cy, p):
    """英文書寫體由左到右揭露（帶邊緣羽化）。"""
    p = cl(p)
    if p <= 0:
        return
    w = int(layer.width * p)
    if w <= 2:
        return
    part = layer.crop((0, 0, w, layer.height))
    if p < 0.99:
        a = np.array(part.getchannel("A"), dtype=np.float32)
        fe = min(56, w)
        a[:, w - fe:] *= np.linspace(1.0, 0.0, fe)[None, :]
        part.putalpha(Image.fromarray(a.astype(np.uint8)))
    base.alpha_composite(part, (int(cx - layer.width // 2), int(cy - layer.height // 2)))


def _disc(base, cx, cy, r, col, alpha=255):
    if r <= 1:
        return
    if alpha >= 255:
        ImageDraw.Draw(base).ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (255,))
    else:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lay).ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (alpha,))
        base.alpha_composite(lay)


def _stamp(base, txt, cx, cy, p, col=VERM, rot=-8):
    """印章蓋下動畫（大→小砸下回彈）。"""
    if p <= 0:
        return
    sc = lerp(2.1, 1.0, back(p, 1.2))
    al = cl(p * 3.0)
    f = get_font(FONT_ZH_SERIF, 58)
    d_tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    tw = int(d_tmp.textlength(txt, font=f))
    bw, bh = tw + 56, 94
    st = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    sd = ImageDraw.Draw(st)
    sd.rounded_rectangle((4, 4, bw - 4, bh - 4), radius=14, fill=col + (235,), outline=PAPER_EDGE + (245,), width=5)
    sd.text((28, 15), txt, font=f, fill=PAPER_EDGE + (255,))
    _place(base, st, cx, cy, scale=sc, rot=rot, alpha=al)


def _hand_circle(base, cx, cy, rx, ry, p, col=VERM):
    """手繪圈起重點（橢圓弧線逐步畫出）。"""
    p = cl(p)
    if p <= 0:
        return
    d = ImageDraw.Draw(base)
    steps = max(2, int(48 * p))
    pts = []
    for k in range(steps + 1):
        ang = -math.pi * 0.65 + (2.12 * math.pi) * (k / 48.0)
        wob = 1.0 + 0.03 * math.sin(ang * 3.0)
        pts.append((cx + rx * wob * math.cos(ang), cy + ry * wob * math.sin(ang)))
    d.line(pts, fill=col + (235,), width=9, joint="curve")


# ---------- 全程主題粒子（柔和光斑微塵） ----------
_RNG_P = random.Random(31)
_MOTES = [
    (_RNG_P.uniform(0, W), _RNG_P.uniform(0, H), _RNG_P.uniform(22, 65), _RNG_P.uniform(3, 9), _RNG_P.uniform(0.3, 0.9))
    for _ in range(38)
]

def _particles(base, t, light_bg):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    col = (140, 115, 70) if light_bg else (235, 220, 185)
    for x0, y0, sp, r, a in _MOTES:
        y = (y0 - sp * t) % (H + 60) - 30
        x = (x0 + math.sin(t * 0.9 + y0 * 0.01) * 26) % W
        d.ellipse((x - r, y - r, x + r, y + r), fill=col + (int(48 * a),))
    base.alpha_composite(lay)


# ---------- 頂欄與底部字幕（與運動畫面分離，只畫一次） ----------
def _chrome(base, t, light_bg):
    col = (36, 30, 24, 215) if light_bg else (240, 232, 214, 210)
    d = ImageDraw.Draw(base)
    f = get_font(FONT_ZH_SANS, 28)
    d.text((56, 102), "● 快門速度", font=f, fill=col)
    brand = "@jimframe"
    d.text((W - 56 - d.textlength(brand, font=f), 102), brand, font=f, fill=col)
    d.line((56, 148, W - 56, 148), fill=col[:3] + (85,), width=2)


def _cam_lcd_pill(base, idx, lt):
    """S1 紙卡風格的相機螢幕參數膠囊（回彈彈入，不與字幕重疊）。"""
    b = BEATS[idx]
    p = back(prog(lt, 0.35, 0.85), 1.55)
    if p <= 0.01:
        return
    pw, ph = 820, 122
    pill = Image.new("RGBA", (pw + 40, ph + 40), (0, 0, 0, 0))
    # 柔陰影
    sh = Image.new("RGBA", pill.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((20, 26, 20 + pw, 26 + ph), radius=22, fill=(0, 0, 0, 125))
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    pill = Image.alpha_composite(pill, sh)

    pd = ImageDraw.Draw(pill)
    pd.rounded_rectangle((20, 20, 20 + pw, 20 + ph), radius=22, fill=INK + (248,), outline=PAPER_EDGE + (255,), width=5)
    # 左上小燈點
    pd.ellipse((46, 42, 60, 56), fill=GOLD + (255,))
    f_lcd = get_font(FONT_COURIER, 42)
    f_note = get_font(FONT_ZH_SANS, 26)
    lcd_txt = b["cam_lcd"]
    note_txt = b["cam_note"]
    pd.text((20 + (pw - pd.textlength(lcd_txt, font=f_lcd)) / 2, 34), lcd_txt, font=f_lcd, fill=GOLD + (255,))
    pd.text((20 + (pw - pd.textlength(note_txt, font=f_note)) / 2, 92), note_txt, font=f_note, fill=CREAM + (235,))
    _place(base, pill, W // 2, 1255, scale=p, rot=0.0)


def _subtitle(base, idx, t, light_bg):
    b = BEATS[idx]
    lt = t - b["t0"]
    p = eo(prog(lt, 0.0, 0.32))
    if p <= 0:
        return
    zh = b["zh"]
    f = get_font(FONT_ZH_SANS, 45)
    lay = Image.new("RGBA", (W, 470), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    lines = wrap_zh(zh, f, 910, d)

    main_col = INK if light_bg else WHITE
    hl_col = VERM if light_bg else GOLD
    stroke = 0 if light_bg else 3

    mark = [False] * len(zh)
    for h in b.get("hl", []):
        k = zh.find(h)
        if k >= 0:
            for j in range(k, k + len(h)):
                mark[j] = True

    y = 10
    pos = 0
    for L in lines:
        x = (W - d.textlength(L, font=f)) / 2
        for ch in L:
            col = hl_col if (pos < len(mark) and mark[pos]) else main_col
            d.text((x, y), ch, font=f, fill=col + (255,), stroke_width=stroke, stroke_fill=(12, 12, 16))
            x += d.textlength(ch, font=f)
            pos += 1
        y += 62

    if "zh2" in b:
        f2 = get_font(FONT_ZH_SANS, 34)
        z2 = b["zh2"]
        d.text(
            ((W - d.textlength(z2, font=f2)) / 2, y + 8),
            z2, font=f2, fill=hl_col + (255,),
            stroke_width=0 if light_bg else 2, stroke_fill=(12, 12, 16),
        )
    else:
        f_en = get_font(FONT_SERIF_ITALIC, 28)
        en = b["en_sub"]
        en_col = (80, 70, 58) if light_bg else (220, 212, 195)
        d.text(((W - d.textlength(en, font=f_en)) / 2, y + 8), en, font=f_en, fill=en_col + (215,))

    if p < 0.99:
        a = lay.getchannel("A").point(lambda v: int(v * p))
        lay.putalpha(a)
    dy = int((1.0 - p) * 28)
    base.alpha_composite(lay, (0, 1385 + dy))


# ---------- 各場畫面（不含頂欄與字幕，方便做轉場） ----------
class S1Assets:
    def __init__(self):
        self.splash_card = _make_paper_card(draw_water_splash(520, 440, phase=0.85, bg=(20, 32, 54, 255)))
        self.runner_card = _make_paper_card(draw_runner(520, 440, phase=0.85, bg=(26, 28, 38, 255)))
        self.trails_card = _make_paper_card(draw_car_trails(540, 430, phase=0.9, bg=(14, 18, 32, 255)))
        self.silk_card = _make_paper_card(draw_silky_water(540, 430, phase=0.7, bg=(18, 34, 42, 255)))
        self.fast_small = _make_paper_card(draw_water_splash(410, 460, phase=0.9, bg=(20, 32, 54, 255)), margin=14)
        self.slow_small = _make_paper_card(draw_car_trails(410, 460, phase=0.95, bg=(14, 18, 32, 255)), margin=14)


def _render_scene_body(assets, idx, lt):
    """渲染第 idx 場（lt 為場內相對秒數）。每 1–1.5 秒必有明確動作。"""
    if idx == 0:
        # 靛藍底＋朱紅大圓＋書寫體＋相機紙卡彈入＋快門開閉
        base = Image.new("RGBA", (W, H), INDIGO + (255,))
        _disc(base, W // 2, 740, int(430 * back(prog(lt, 0.0, 0.55), 1.3)), VERM)
        sc_txt = _text_layer("Shutter Speed", FONT_SCRIPT, 118, CREAM + (255,))
        _reveal_script(base, sc_txt, W // 2, 275, eo(prog(lt, 0.05, 1.05)))

        # 卡片彈入（0.15s–0.75s）＋快門在 1.1s 眨眼一次
        open_r = 0.25 + 0.55 * math.sin(prog(lt, 0.95, 2.2) * math.pi)
        cam_card = _make_paper_card(draw_shutter_lens(620, 620, open_ratio=open_r, bg=(16, 20, 34, 255)))
        p_in = back(prog(lt, 0.12, 0.72), 1.5)
        cy = lerp(-240, 740, p_in)
        rot = lerp(-12, -3.5, eo(prog(lt, 0.12, 0.85))) + math.sin(lt * 2.1) * 1.2
        _place(base, cam_card, W // 2, cy, scale=lerp(0.84, 1.0, p_in), rot=rot)

        # 1.2s 金色問號膠囊彈出（放在卡片右上角，不壓下方相機參數）
        p_q = back(prog(lt, 1.15, 1.65), 1.8)
        if p_q > 0.01:
            q_im = _text_layer("快 vs 慢？", FONT_ZH_SERIF, 54, GOLD + (255,), stroke=3, sfill=INDIGO)
            _place(base, q_im, W // 2 + 230, 410, scale=p_q, rot=6.0)
        _cam_lcd_pill(base, idx, lt)
        return base

    if idx == 1:
        # 米色底＋靛藍大圓＋相機睜眼卡片＋手繪紅圈＋「睜眼」印章蓋下震動
        base = Image.new("RGBA", (W, H), CREAM + (255,))
        _disc(base, W // 2, 740, int(410 * eo(prog(lt, 0.0, 0.55))), INDIGO)

        open_r = 0.10 + 0.80 * eo(prog(lt, 0.75, 1.75)) - 0.55 * eo(prog(lt, 2.2, 2.8))
        cam_card = _make_paper_card(draw_shutter_lens(620, 620, open_ratio=cl(open_r, 0.1, 0.9), bg=(18, 22, 34, 255)))
        p_in = back(prog(lt, 0.08, 0.68), 1.5)
        _place(base, cam_card, lerp(-280, W // 2, p_in), 740, rot=lerp(-14, 3.0, p_in))

        sc_txt = _text_layer("Open & Close", FONT_SCRIPT, 108, INDIGO + (255,))
        _reveal_script(base, sc_txt, W // 2, 270, eo(prog(lt, 0.25, 1.25)))

        # 1.15s 手繪朱紅圓圈圈起鏡頭
        _hand_circle(base, W // 2, 740, 210, 210, prog(lt, 1.15, 1.90), col=VERM)

        # 1.95s 印章「睜眼」蓋下＋微震動
        p_st = prog(lt, 1.95, 2.35)
        _stamp(base, "睜眼時間", W // 2 + 200, 1065, p_st, col=VERM, rot=-7)
        _cam_lcd_pill(base, idx, lt)
        if 1.95 <= lt <= 2.25:
            amp = int(12 * (1.0 - (lt - 1.95) / 0.30))
            dx = int(math.sin(lt * 75) * amp)
            dy = int(math.cos(lt * 65) * amp)
            shaken = Image.new("RGBA", (W, H), CREAM + (255,))
            shaken.alpha_composite(base, (dx, dy))
            return shaken
        return base

    if idx == 2:
        # 墨黑底＋靛藍大圓＋水花紙卡彈入（左）＋跑步者紙卡彈入（右）＋「凍結」關鍵字跳出
        base = Image.new("RGBA", (W, H), INK + (255,))
        _disc(base, 310, 560, int(340 * eo(prog(lt, 0.0, 0.5))), INDIGO)
        _disc(base, 780, 960, int(290 * eo(prog(lt, 0.85, 1.35))), GREEN)

        sc_txt = _text_layer("Freeze Motion", FONT_SCRIPT, 110, GOLD + (255,))
        _reveal_script(base, sc_txt, W // 2, 265, eo(prog(lt, 0.05, 0.95)))

        # 卡片 1：水花（0.15s 彈入）
        p1 = back(prog(lt, 0.15, 0.78), 1.6)
        _place(base, assets.splash_card, lerp(-280, 390, p1), 590, rot=lerp(-16, -5.5, p1))

        # 卡片 2：跑步的人（1.15s 彈入）
        p2 = back(prog(lt, 1.15, 1.78), 1.6)
        _place(base, assets.runner_card, lerp(W + 280, 690, p2), 960, rot=lerp(16, 5.0, p2))

        # 2.15s 關鍵字「凍結」逐字彈出（置於左下空白區，讓出下方相機參數列）
        for k, ch in enumerate("凍結"):
            pk = back(prog(lt, 2.05 + k * 0.14, 2.38 + k * 0.14), 1.8)
            if pk > 0.01:
                tl = _text_layer(ch, FONT_ZH_SERIF, 74, GOLD + (255,), stroke=3, sfill=INK)
                _place(base, tl, 195 + k * 105, 1020, scale=pk, rot=-4.0)
        _cam_lcd_pill(base, idx, lt)
        return base

    if idx == 3:
        # 靛藍底＋深綠大圓＋車燈光軌卡＋流水成絲卡＋金色掃光
        base = Image.new("RGBA", (W, H), INDIGO + (255,))
        _disc(base, 720, 560, int(350 * eo(prog(lt, 0.0, 0.55))), GREEN)

        sc_txt = _text_layer("Light & Silk", FONT_SCRIPT, 112, CREAM + (255,))
        _reveal_script(base, sc_txt, W // 2, 265, eo(prog(lt, 0.05, 0.95)))

        p1 = back(prog(lt, 0.12, 0.75), 1.55)
        _place(base, assets.trails_card, lerp(W + 300, 660, p1), 585, rot=lerp(12, 4.5, p1))

        p2 = back(prog(lt, 1.15, 1.78), 1.55)
        _place(base, assets.silk_card, lerp(-300, 410, p2), 975, rot=lerp(-14, -4.5, p2))

        # 2.1s 金色斜向掃光條橫跨畫面
        ps = prog(lt, 2.05, 2.85)
        if 0.0 < ps < 1.0:
            sx = int(lerp(-220, W + 220, eio(ps)))
            gl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(gl).polygon([(sx - 90, 320), (sx + 40, 320), (sx - 120, 1260), (sx - 250, 1260)], fill=GOLD + (78,))
            gl = gl.filter(ImageFilter.GaussianBlur(18))
            base = Image.alpha_composite(base, gl)
        _cam_lcd_pill(base, idx, lt)
        return base

    if idx == 4:
        # 朱紅底＋墨黑大圓＋手震卡片掉入晃動＋警戒印章蓋下震動
        base = Image.new("RGBA", (W, H), VERM + (255,))
        _disc(base, W // 2, 740, int(410 * eo(prog(lt, 0.0, 0.5))), INK)

        sc_txt = _text_layer("Camera Shake", FONT_SCRIPT, 108, CREAM + (255,))
        _reveal_script(base, sc_txt, W // 2, 265, eo(prog(lt, 0.1, 1.05)))

        shake_card = _make_paper_card(draw_handheld_shake(620, 620, phase=lt * 0.6, bg=(26, 18, 22, 255)))
        p_in = back(prog(lt, 0.10, 0.68), 1.5)
        wob_x = math.sin(lt * 26.0) * 14 * prog(lt, 0.65, 0.95)
        wob_r = math.sin(lt * 20.0) * 2.5 * prog(lt, 0.65, 0.95)
        _place(base, shake_card, W // 2 + wob_x, lerp(-260, 745, p_in), rot=wob_r)

        # 1.45s 印章「手震糊掉」砸下＋畫面震動
        _stamp(base, "手震糊掉", W // 2 + 190, 1060, prog(lt, 1.45, 1.88), col=INK, rot=-6)
        _cam_lcd_pill(base, idx, lt)
        if 1.45 <= lt <= 1.78:
            amp = int(14 * (1.0 - (lt - 1.45) / 0.33))
            dx = int(math.sin(lt * 80) * amp)
            dy = int(math.cos(lt * 70) * amp)
            shaken = Image.new("RGBA", (W, H), VERM + (255,))
            shaken.alpha_composite(base, (dx, dy))
            return shaken
        return base

    # idx == 5：結語 — 米色底＋左右雙卡片擺動＋VS 圓章＋追蹤膠囊
    base = Image.new("RGBA", (W, H), CREAM + (255,))
    _disc(base, W // 2, 740, int(440 * eo(prog(lt, 0.0, 0.5))), INDIGO)

    sc_txt = _text_layer("Fast or Slow", FONT_SCRIPT, 110, INDIGO + (255,))
    _reveal_script(base, sc_txt, W // 2, 265, eo(prog(lt, 0.05, 0.95)))

    p1 = back(prog(lt, 0.12, 0.72), 1.6)
    p2 = back(prog(lt, 0.28, 0.88), 1.6)
    swing = math.sin(lt * 2.8) * 3.0
    _place(base, assets.fast_small, lerp(-240, 295, p1), 735, rot=-5.0 + swing)
    _place(base, assets.slow_small, lerp(W + 240, 785, p2), 735, rot=5.0 - swing)

    # 卡片下方標籤
    if lt > 0.75:
        a_lbl = eo(prog(lt, 0.75, 1.15))
        _place(base, _text_layer("調快＝凍結", FONT_ZH_SERIF, 44, CREAM + (255,), stroke=3, sfill=INDIGO), 295, 1055, alpha=a_lbl)
        _place(base, _text_layer("調慢＝動感", FONT_ZH_SERIF, 44, GOLD + (255,), stroke=3, sfill=INDIGO), 785, 1055, alpha=a_lbl)

    # 1.15s 中央 VS 圓章彈出
    p_vs = back(prog(lt, 1.10, 1.55), 1.8)
    if p_vs > 0.01:
        vs = Image.new("RGBA", (150, 150), (0, 0, 0, 0))
        vd = ImageDraw.Draw(vs)
        vd.ellipse((6, 6, 144, 144), fill=VERM + (255,), outline=CREAM + (255,), width=6)
        f_vs = get_font(FONT_SERIF_ITALIC, 54)
        tw = vd.textlength("VS", font=f_vs)
        vd.text((75 - tw / 2, 42), "VS", font=f_vs, fill=CREAM + (255,))
        _place(base, vs, W // 2, 735, scale=p_vs)

    # 下方顯示快慢參數對照條
    _cam_lcd_pill(base, idx, lt)
    return base


def _apply_transition(prev_img, cur_img, idx, tp):
    """有動機的轉場：圓形擴散、色塊掃過、左右開門。"""
    p = eio(tp)
    if idx in (1, 4):
        # 圓形擴散
        r = int(math.hypot(W, H) * 0.65 * p)
        mask = Image.new("L", (W, H), 0)
        ImageDraw.Draw(mask).ellipse((W // 2 - r, H // 2 - r, W // 2 + r, H // 2 + r), fill=255)
        out = prev_img.copy()
        out.paste(cur_img, (0, 0), mask)
        return out
    if idx == 2:
        # 由右向左色塊掃過
        x = int(W * (1.0 - p))
        out = prev_img.copy()
        out.paste(cur_img.crop((x, 0, W, H)), (x, 0))
        return out
    if idx == 3:
        # 左右開門
        half = int((W // 2) * p)
        out = prev_img.copy()
        if half > 0:
            out.paste(cur_img.crop((W // 2 - half, 0, W // 2 + half, H)), (W // 2 - half, 0))
        return out
    # 由下往上掃過
    y = int(H * (1.0 - p))
    out = prev_img.copy()
    out.paste(cur_img.crop((0, y, W, H)), (0, y))
    return out


# ---------- S1 音效合成（沿用 tools/video-styles/sfx_synth.py 語彙） ----------
def build_audio_s1(wav_path):
    L = int(DUR * SR)
    out = np.zeros(L, dtype=np.float64)
    rng = np.random.default_rng(11)

    def add(t_sec, s, g):
        i = int(t_sec * SR)
        if i < 0:
            return
        seg = s[:max(0, L - i)]
        out[i:i + len(seg)] += seg * g

    def whoosh(d=0.45):
        n = int(d * SR)
        x = rng.standard_normal(n)
        t = np.linspace(0, 1, n)
        a = 0.02 + 0.24 * np.sin(np.pi * t) ** 2
        y = np.zeros(n)
        v1 = v2 = 0.0
        for k in range(n):
            v1 += a[k] * (x[k] - v1)
            v2 += a[k] * 0.3 * (x[k] - v2)
            y[k] = v1 - v2
        return y * (np.sin(np.pi * t) ** 1.5) * 2.8

    def pop():
        n = int(0.11 * SR)
        t = np.arange(n) / SR
        f = 880 * np.exp(-t * 28) + 290
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * env_ad(n, 0.002, 0.038)

    def thud():
        n = int(0.55 * SR)
        t = np.arange(n) / SR
        s = np.sin(2 * np.pi * (58 + 58 * np.exp(-t * 20)) * t) * env_ad(n, 0.003, 0.16)
        nz = lp1(rng.standard_normal(n), 0.09) * env_ad(n, 0.001, 0.028) * 2.6
        return s + nz

    def scribble(d=0.8):
        n = int(d * SR)
        x = lp1(rng.standard_normal(n), 0.28)
        am = 0.5 + 0.5 * np.sin(2 * np.pi * np.cumsum(7 + 5 * rng.random(n)) / SR)
        return x * am * np.sin(np.pi * np.linspace(0, 1, n)) * 0.85

    def shimmer():
        n = int(1.0 * SR)
        t = np.arange(n) / SR
        y = np.zeros(n)
        for k, f in enumerate([1320, 1760, 2093, 2640]):
            st = int(k * 0.16 * SR)
            tt = t[:n - st]
            y[st:] += np.sin(2 * np.pi * f * tt) * np.exp(-tt * 3.0) * 0.24
        return y

    # 轉場 whoosh
    for b in BEATS[1:]:
        add(b["t0"] - 0.04, whoosh(0.42), 0.36)
    # 卡片彈入 pop
    for ts in [0.15, 1.18, 2.52, 5.58, 6.58, 7.48, 8.75, 9.78, 11.95, 14.75, 14.92, 15.72, 16.40]:
        add(ts, pop(), 0.32)
    # 印章重擊 thud
    for ts in [4.35, 13.25]:
        add(ts, thud(), 0.52)
    # 書寫／手繪圈 scribble
    for ts, d in [(0.1, 0.85), (2.7, 0.85), (3.55, 0.65), (5.5, 0.8), (8.7, 0.8)]:
        add(ts, scribble(d), 0.10)
    # 掃光 shimmer
    add(10.65, shimmer(), 0.24)

    write_wav(wav_path, out)


def render_s1(out_mp4, tmp_wav):
    print("[S1] 合成音訊...")
    build_audio_s1(tmp_wav)
    assets = S1Assets()
    trans_d = 0.36
    # 預先快取每一場結束時的底圖（不含頂欄與字幕）供轉場使用
    end_frames = []
    for i, b in enumerate(BEATS):
        end_frames.append(_render_scene_body(assets, i, b["t1"] - b["t0"]))

    def frames():
        for fi in range(N_FRAMES):
            t = fi / FPS
            idx = 0
            for i, b in enumerate(BEATS):
                if b["t0"] <= t < b["t1"]:
                    idx = i
                    break
            else:
                idx = len(BEATS) - 1

            b = BEATS[idx]
            lt = t - b["t0"]
            cur = _render_scene_body(assets, idx, lt)
            if idx > 0 and lt < trans_d:
                cur = _apply_transition(end_frames[idx - 1], cur, idx, lt / trans_d)

            light_bg = SCENE_LIGHT[idx]
            _particles(cur, t, light_bg)
            _chrome(cur, t, light_bg)
            _subtitle(cur, idx, t, light_bg)
            yield cur

    print(f"[S1] 渲染影片 ({N_FRAMES} 格) -> {out_mp4}")
    encode_video(frames(), tmp_wav, out_mp4)
    print("[S1] 完成！")
