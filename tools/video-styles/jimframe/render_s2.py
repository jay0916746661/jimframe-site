"""S2 拼貼雜誌風（Collage / Mixed Media）：紙張紋理、半色調網點、手剪白邊、膠帶、勒索信字、10fps 逐格手作感。"""
import math
import random
import numpy as np
from PIL import Image, ImageDraw

from common import (
    W, H, FPS, DUR, N_FRAMES, SR, BEATS,
    FONT_ZH_SANS, FONT_DISPLAY_BOLD, FONT_IMPACT,
    FONT_TYPEWRITER, FONT_COURIER, FONT_FUTURA, FONT_MARKER,
    get_font, cl, prog, wrap_zh,
    lp1, env_ad, write_wav, encode_video,
)
from illustrations import (
    draw_shutter_lens, draw_water_splash, draw_runner,
    draw_car_trails, draw_silky_water, draw_handheld_shake,
    make_paper_texture, to_halftone, make_cutout, make_tape,
)

INK = (20, 20, 22)
PAPER = (242, 236, 224)
BLUE = (43, 43, 224)       # 電光藍 #2B2BE0（S2 單一主強調色）
WARN_RED = (214, 42, 42)   # 僅手震警告頁點綴
YELLOW_HL = (252, 232, 74, 150)  # 螢光筆畫線
RANSOM_FONTS = [FONT_IMPACT, FONT_FUTURA, FONT_COURIER, FONT_MARKER, FONT_DISPLAY_BOLD]


def _place_jitter(base, layer, cx, cy, rot=0.0, rng=None, jitter_px=2.5, jitter_rot=1.1):
    """逐格貼上（不回彈、每格微抖動 1–3px 與微旋轉）。"""
    if rng is not None:
        cx += rng.uniform(-jitter_px, jitter_px)
        cy += rng.uniform(-jitter_px, jitter_px)
        rot += rng.uniform(-jitter_rot, jitter_rot)
    im = layer
    if abs(rot) > 0.05:
        im = im.rotate(rot, Image.BILINEAR, expand=True)
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def _make_ransom_letter(ch, idx, accent=BLUE):
    """把單一字母做成剪報勒索信紙片（不同字體、底色、角度）。"""
    rng = random.Random(idx * 37 + ord(ch))
    fspec = RANSOM_FONTS[idx % len(RANSOM_FONTS)]
    fsize = rng.randint(66, 86)
    f = get_font(fspec, fsize)

    palette_mode = idx % 4
    if palette_mode == 0:
        bg, fg = INK, PAPER
    elif palette_mode == 1:
        bg, fg = (250, 247, 240), INK
    elif palette_mode == 2:
        bg, fg = accent, (255, 255, 255)
    else:
        bg, fg = (232, 224, 206), INK

    b = f.getbbox(ch)
    tw, th = b[2] - b[0], b[3] - b[1]
    pad_x, pad_y = rng.randint(14, 22), rng.randint(12, 18)
    cw, ch_h = tw + pad_x * 2, th + pad_y * 2
    tile = Image.new("RGBA", (cw + 12, ch_h + 12), (0, 0, 0, 0))
    d = ImageDraw.Draw(tile)
    # 淺紙影
    d.rectangle((8, 9, cw + 8, ch_h + 9), fill=(20, 18, 16, 65))
    # 紙片本體
    d.rectangle((4, 4, cw + 4, ch_h + 4), fill=bg + (255,), outline=(60, 58, 54, 190), width=2)
    d.text((4 + pad_x - b[0], 4 + pad_y - b[1]), ch, font=f, fill=fg + (255,))
    base_rot = rng.uniform(-9.0, 9.0)
    return tile, base_rot


def _draw_ransom_word(base, word, cx, cy, visible_count, rng, accent=BLUE):
    """字母一個個啪啪貼上成一行勒索信標題（空白不畫紙片，留間距）。"""
    items = []
    for i, ch in enumerate(word):
        if ch == " ":
            items.append((None, 0.0, 28))
        else:
            tile, rot = _make_ransom_letter(ch, i, accent=accent)
            items.append((tile, rot, tile.width))
    total_w = sum(it[2] for it in items) + (len(items) - 1) * 4
    x = cx - total_w / 2
    shown = 0
    for i, (tile, base_rot, w_it) in enumerate(items):
        if tile is not None:
            if shown < visible_count:
                _place_jitter(base, tile, x + w_it / 2, cy + (i % 2 - 0.5) * 10, rot=base_rot, rng=rng, jitter_px=2.0, jitter_rot=1.2)
            shown += 1
        x += w_it + 4


def _draw_magazine_frame(base, page_idx, accent=BLUE):
    """雜誌版面：上方 6 頁進度點＋頁碼＋粗黑邊線＋底部 Work by @jimframe 來源列。"""
    d = ImageDraw.Draw(base)
    f_tw = get_font(FONT_TYPEWRITER, 26)
    # 頂部細格線與頁碼點
    d.line((52, 92, W - 52, 92), fill=INK + (210,), width=3)
    d.text((56, 108), f"PAGE 0{page_idx + 1} / 06", font=f_tw, fill=INK + (230,))

    # 6 顆進度圓點（右上）
    dot_x0 = W - 56 - 5 * 34
    for k in range(6):
        cx = dot_x0 + k * 34
        cy = 122
        if k == page_idx:
            d.ellipse((cx - 10, cy - 10, cx + 10, cy + 10), fill=accent + (255,))
        else:
            d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), outline=INK + (210,), width=2)
    d.line((52, 152, W - 52, 152), fill=INK + (170,), width=2)

    # 底部雜誌來源列
    d.line((52, H - 134, W - 52, H - 134), fill=INK + (180,), width=2)
    d.text((56, H - 114), "WORK BY @JIMFRAME", font=f_tw, fill=INK + (225,))
    right_lbl = "PHOTO NOTES // ISSUE 01"
    d.text((W - 56 - d.textlength(right_lbl, font=f_tw), H - 114), right_lbl, font=f_tw, fill=INK + (190,))


def _draw_s2_lcd_sticker(base, idx, rng, accent=BLUE):
    """S2 拼貼風剪報相機參數貼片（厚白紙邊＋黑底等寬數字＋逐格微抖）。"""
    b = BEATS[idx]
    pw, ph = 880, 114
    pad = 14
    st = Image.new("RGBA", (pw + pad * 2 + 14, ph + pad * 2 + 14), (0, 0, 0, 0))
    d = ImageDraw.Draw(st)
    # 淺陰影
    d.rectangle((pad + 6, pad + 8, pw + pad + 6, ph + pad + 8), fill=(18, 16, 14, 72))
    # 手剪厚白紙邊
    d.rectangle((4, 4, pw + pad * 2 - 4, ph + pad * 2 - 4), fill=(250, 248, 243, 255), outline=(140, 135, 126, 210), width=2)
    # 黑底相機螢幕區
    d.rectangle((pad, pad, pw + pad, ph + pad), fill=INK + (255,))
    # 左側強調色標記塊
    d.rectangle((pad + 14, pad + 16, pad + 26, ph + pad - 16), fill=accent + (255,))
    f_lcd = get_font(FONT_COURIER, 40)
    f_note = get_font(FONT_ZH_SANS, 25)
    lcd_txt = b["cam_lcd"]
    note_txt = b["cam_note"]
    d.text((pad + (pw - d.textlength(lcd_txt, font=f_lcd)) / 2, pad + 14), lcd_txt, font=f_lcd, fill=(255, 255, 255, 255))
    d.text((pad + (pw - d.textlength(note_txt, font=f_note)) / 2, pad + 68), note_txt, font=f_note, fill=(215, 210, 198, 245))
    _place_jitter(base, st, W // 2, 425, rot=-1.2 if idx % 2 == 0 else 1.2, rng=rng, jitter_px=2.0, jitter_rot=0.7)


def _draw_zh_caption(base, idx, rng, accent=BLUE):
    """雜誌內文＋螢光筆畫線重點，清楚呈現 T041 共用文稿。"""
    b = BEATS[idx]
    d = ImageDraw.Draw(base)
    f_zh = get_font(FONT_ZH_SANS, 41)
    zh = b["zh"]
    lines = wrap_zh(zh, f_zh, 890, d)

    # 貼一張微偏斜的白紙剪報條當字幕底，讓文字在紙紋上超清楚
    line_h = 56
    box_h = len(lines) * line_h + (62 if "zh2" in b else 32)
    strip = Image.new("RGBA", (968, box_h), (252, 250, 245, 245))
    sd = ImageDraw.Draw(strip)
    sd.rectangle((0, 0, 967, box_h - 1), outline=INK + (235,), width=4)

    # 找出高亮字索引
    mark = [False] * len(zh)
    for h in b.get("hl", []):
        k = zh.find(h)
        if k >= 0:
            for j in range(k, k + len(h)):
                mark[j] = True

    y = 16
    pos = 0
    for L in lines:
        x = (968 - sd.textlength(L, font=f_zh)) / 2
        for ch in L:
            cw = sd.textlength(ch, font=f_zh)
            if pos < len(mark) and mark[pos]:
                # 螢光筆畫底線／色帶
                sd.rectangle((x - 2, y + 26, x + cw + 2, y + 46), fill=YELLOW_HL)
            sd.text((x, y), ch, font=f_zh, fill=INK + (255,))
            x += cw
            pos += 1
        y += line_h

    if "zh2" in b:
        f2 = get_font(FONT_ZH_SANS, 32)
        z2 = b["zh2"]
        tw = sd.textlength(z2, font=f2)
        tx = (968 - tw) / 2
        sd.rectangle((tx - 10, y + 2, tx + tw + 10, y + 44), fill=accent + (255,))
        sd.text((tx, y + 4), z2, font=f2, fill=(255, 255, 255, 255))

    _place_jitter(base, strip, W // 2, 1525, rot=-0.8 if idx % 2 == 0 else 0.8, rng=rng, jitter_px=1.6, jitter_rot=0.5)


class S2Assets:
    def __init__(self):
        # 3 張不同種子的紙張紋理，逐格輪換產生真實翻拍紙感
        self.papers = [make_paper_texture(W, H, seed=40 + k) for k in range(3)]
        self.tape_a = make_tape(165, 42, angle=-18)
        self.tape_b = make_tape(155, 40, angle=20)

        # 所有示意圖先轉成印刷半色調網點＋手剪白紙邊
        self.cam_closed = make_cutout(to_halftone(draw_shutter_lens(540, 540, 0.16, bg=(235, 232, 224, 255), accent=BLUE), accent=BLUE, dot_step=8), border=14, seed=1)
        self.cam_open = make_cutout(to_halftone(draw_shutter_lens(580, 580, 0.86, bg=(235, 232, 224, 255), accent=BLUE), accent=BLUE, dot_step=8), border=14, seed=2)
        self.splash_big = make_cutout(to_halftone(draw_water_splash(560, 480, 0.9, bg=(236, 236, 232, 255), water_col=BLUE, accent=INK), accent=BLUE, dot_step=8), border=14, seed=3)
        self.runner_small = make_cutout(to_halftone(draw_runner(340, 320, 0.9, bg=(242, 238, 230, 255), fg=INK, accent=BLUE), accent=BLUE, dot_step=7), border=12, seed=4)
        self.trails_cut = make_cutout(to_halftone(draw_car_trails(580, 430, 0.92, bg=(30, 32, 40, 255), red_col=BLUE, amber_col=(245, 240, 228)), accent=BLUE, dot_step=8), border=14, seed=5)
        self.silk_cut = make_cutout(to_halftone(draw_silky_water(430, 410, 0.7, bg=(36, 40, 46, 255), silk_col=(245, 242, 235), rock_col=INK), accent=BLUE, dot_step=7), border=12, seed=6)
        self.shake_cut = make_cutout(to_halftone(draw_handheld_shake(580, 560, 0.65, bg=(238, 234, 226, 255), fg=INK, warn=WARN_RED), accent=WARN_RED, dot_step=8), border=14, seed=7)
        self.fast_mini = make_cutout(to_halftone(draw_water_splash(380, 380, 0.9, bg=(236, 236, 232, 255), water_col=BLUE, accent=INK), accent=BLUE, dot_step=7), border=12, seed=8)
        self.slow_mini = make_cutout(to_halftone(draw_car_trails(380, 380, 0.95, bg=(30, 32, 40, 255), red_col=BLUE, amber_col=(245, 240, 228)), accent=BLUE, dot_step=7), border=12, seed=9)


def _render_s2_step(assets, idx, lt, step_idx):
    """以 10fps 逐格渲染單頁拼貼雜誌畫面。"""
    rng = random.Random(step_idx * 101 + idx * 17)
    accent = WARN_RED if idx == 4 else BLUE
    base = assets.papers[step_idx % len(assets.papers)].copy()
    _draw_magazine_frame(base, idx, accent=accent)

    d = ImageDraw.Draw(base)
    f_big = get_font(FONT_DISPLAY_BOLD, 118)
    f_tw = get_font(FONT_TYPEWRITER, 28)

    # 雜誌大標（背景層，待會會刻意被前景剪紙壓住一角，呈現多層疊貼）
    big_titles = ["SHUTTER", "OPEN EYE", "FREEZE", "TRAILS", "SHAKE!", "FAST/SLOW"]
    big_txt = big_titles[idx]
    d.text((62, 185), big_txt, font=f_big, fill=INK + (235,))

    # 兩欄打字機雜誌註記小字
    d.text((66, 318), "FIG. 0" + str(idx + 1) + " //", font=f_tw, fill=accent + (235,))
    d.text((230, 318), BEATS[idx]["en_sub"], font=f_tw, fill=INK + (205,))

    # 剪報相機螢幕參數貼片（每頁都有！）
    _draw_s2_lcd_sticker(base, idx, rng, accent=accent)

    # 勒索信字母一個個啪啪貼上
    rword = BEATS[idx]["ransom"]
    n_vis = min(len(rword.replace(" ", "")), int(lt / 0.06) + 3)
    _draw_ransom_word(base, rword, W // 2, 1315, n_vis, rng, accent=accent)

    # 各頁剪報貼片＋故意的大小反差＋膠帶（啪一下落定，不回彈）
    if idx == 0:
        # 巨大相機鏡頭剪報＋膠帶固定
        cam = assets.cam_open if (step_idx % 8) < 4 else assets.cam_closed
        _place_jitter(base, cam, 555, 845, rot=-4.0, rng=rng)
        if lt >= 0.3:
            _place_jitter(base, assets.tape_a, 335, 580, rot=0, rng=rng, jitter_px=1.2, jitter_rot=0.5)
        if lt >= 0.6:
            _place_jitter(base, assets.tape_b, 785, 1085, rot=0, rng=rng, jitter_px=1.2, jitter_rot=0.5)

    elif idx == 1:
        # 開合交替（逐格展現睜眼→閉眼→睜眼）＋電光藍框線＋打字機標籤
        is_open = (lt < 0.7) or (1.2 <= lt < 2.2)
        cam = assets.cam_open if is_open else assets.cam_closed
        _place_jitter(base, cam, 540, 855, rot=3.5 if is_open else -3.5, rng=rng)
        _place_jitter(base, assets.tape_a, 320, 565, rot=0, rng=rng, jitter_px=1.5)
        if lt >= 0.9:
            tag = Image.new("RGBA", (310, 74), accent + (255,))
            td = ImageDraw.Draw(tag)
            td.text((24, 18), "EYE: OPEN" if is_open else "EYE: SHUT", font=get_font(FONT_COURIER, 40), fill=(255, 255, 255, 255))
            _place_jitter(base, tag, 770, 610, rot=6.0, rng=rng)

    elif idx == 2:
        # 比例反差：巨大水花剪報＋小小跑者剪報貼在右下
        _place_jitter(base, assets.splash_big, 455, 760, rot=-5.0, rng=rng)
        _place_jitter(base, assets.tape_a, 240, 520, rot=0, rng=rng, jitter_px=1.4)
        if lt >= 0.75:
            _place_jitter(base, assets.runner_small, 775, 1040, rot=7.5, rng=rng)
            _place_jitter(base, assets.tape_b, 860, 885, rot=0, rng=rng, jitter_px=1.4)

    elif idx == 3:
        # 車燈半色調剪報橫貼＋流水剪報疊貼在下方
        _place_jitter(base, assets.trails_cut, 535, 725, rot=3.5, rng=rng)
        _place_jitter(base, assets.tape_b, 785, 525, rot=0, rng=rng, jitter_px=1.4)
        if lt >= 0.85:
            _place_jitter(base, assets.silk_cut, 350, 1020, rot=-6.0, rng=rng)
            _place_jitter(base, assets.tape_a, 180, 835, rot=0, rng=rng, jitter_px=1.4)

    elif idx == 4:
        # 手震剪報刻意大幅逐格抖動＋警示紅標籤貼上
        _place_jitter(base, assets.shake_cut, 540, 855, rot=rng.uniform(-5.5, 5.5), rng=rng, jitter_px=9.0, jitter_rot=3.0)
        _place_jitter(base, assets.tape_a, 300, 570, rot=0, rng=rng, jitter_px=2.0)
        if lt >= 0.9:
            stamp = Image.new("RGBA", (340, 82), WARN_RED + (245,))
            sd = ImageDraw.Draw(stamp)
            sd.text((22, 18), "HAND SHAKE!", font=get_font(FONT_IMPACT, 46), fill=(255, 255, 255, 255))
            _place_jitter(base, stamp, 745, 1110, rot=-8.0, rng=rng, jitter_px=4.0)

    else:
        # 第 6 頁結語：左快右慢兩張剪報並貼＋膠帶
        _place_jitter(base, assets.fast_mini, 315, 815, rot=-6.0, rng=rng)
        _place_jitter(base, assets.tape_a, 240, 610, rot=0, rng=rng, jitter_px=1.3)
        if lt >= 0.25:
            _place_jitter(base, assets.slow_mini, 765, 855, rot=5.5, rng=rng)
            _place_jitter(base, assets.tape_b, 840, 650, rot=0, rng=rng, jitter_px=1.3)
        # 標籤
        lbl_f = Image.new("RGBA", (220, 56), INK + (255,))
        ImageDraw.Draw(lbl_f).text((24, 10), "調快＝凍結", font=get_font(FONT_ZH_SANS, 34), fill=PAPER + (255,))
        _place_jitter(base, lbl_f, 315, 1070, rot=-2.0, rng=rng)
        if lt >= 0.25:
            lbl_s = Image.new("RGBA", (220, 56), accent + (255,))
            ImageDraw.Draw(lbl_s).text((24, 10), "調慢＝動感", font=get_font(FONT_ZH_SANS, 34), fill=(255, 255, 255, 255))
            _place_jitter(base, lbl_s, 765, 1100, rot=2.0, rng=rng)

    # 底部中文文稿剪報條（帶螢光筆劃重點）
    _draw_zh_caption(base, idx, rng, accent=accent)
    return base


# ---------- S2 音效合成：紙張摩擦、膠帶撕、剪刀、機械快門、打字機 ----------
def build_audio_s2(wav_path):
    L = int(DUR * SR)
    out = np.zeros(L, dtype=np.float64)
    rng = np.random.default_rng(22)

    def add(t_sec, s, g):
        i = int(t_sec * SR)
        if i < 0:
            return
        seg = s[:max(0, L - i)]
        out[i:i + len(seg)] += seg * g

    def paper_rustle(d=0.22):
        n = int(d * SR)
        x = rng.standard_normal(n)
        y = lp1(x, 0.45) - lp1(x, 0.12)
        return y * env_ad(n, 0.015, 0.075) * 2.2

    def tape_rip(d=0.18):
        n = int(d * SR)
        x = rng.standard_normal(n)
        t = np.linspace(0, 1, n)
        y = (lp1(x, 0.65) - lp1(x, 0.25)) * (0.6 + 0.4 * np.sin(2 * np.pi * 45 * t))
        return y * env_ad(n, 0.008, 0.06) * 2.5

    def typewriter_clack():
        n = int(0.045 * SR)
        t = np.arange(n) / SR
        s = rng.standard_normal(n) * env_ad(n, 0.0006, 0.005)
        s += np.sin(2 * np.pi * 1650 * t) * env_ad(n, 0.0005, 0.008) * 0.4
        return s

    def shutter_mech():
        n = int(0.09 * SR)
        s = np.zeros(n)
        c1 = rng.standard_normal(int(0.025 * SR)) * env_ad(int(0.025 * SR), 0.0005, 0.006)
        c2 = lp1(rng.standard_normal(int(0.03 * SR)), 0.4) * env_ad(int(0.03 * SR), 0.001, 0.009)
        s[:len(c1)] += c1
        off = int(0.045 * SR)
        s[off:off + len(c2)] += c2 * 0.85
        return s

    # 每頁翻頁紙張聲＋機械快門＋勒索信逐字打字機貼上聲
    for b in BEATS:
        t0 = b["t0"]
        add(t0, paper_rustle(0.24), 0.55)
        add(t0 + 0.04, shutter_mech(), 0.50)
        for k in range(len(b["ransom"])):
            add(t0 + 0.10 + k * 0.11, typewriter_clack(), 0.22)
    # 膠帶撕貼聲
    for ts in [0.30, 0.60, 2.70, 6.15, 9.45, 12.10, 15.05]:
        add(ts, tape_rip(0.18), 0.35)

    write_wav(wav_path, out)


def render_s2(out_mp4, tmp_wav):
    print("[S2] 合成音訊...")
    build_audio_s2(tmp_wav)
    assets = S2Assets()
    step_hold = 3  # 30fps / 3 = 10fps 逐格動畫

    def frames():
        cached_frame = None
        for fi in range(N_FRAMES):
            if fi % step_hold == 0 or cached_frame is None:
                t = fi / FPS
                idx = 0
                for i, b in enumerate(BEATS):
                    if b["t0"] <= t < b["t1"]:
                        idx = i
                        break
                else:
                    idx = len(BEATS) - 1
                lt = t - BEATS[idx]["t0"]
                cached_frame = _render_s2_step(assets, idx, lt, fi // step_hold)
            yield cached_frame

    print(f"[S2] 渲染影片 ({N_FRAMES} 格，10fps 逐格輸出 30fps) -> {out_mp4}")
    encode_video(frames(), tmp_wav, out_mp4)
    print("[S2] 完成！")
