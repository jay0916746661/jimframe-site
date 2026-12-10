"""S0 現行版：示意圖卡＋字卡依序淡入淡出＋慢推（Ken Burns）。"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from common import (
    W, H, FPS, DUR, N_FRAMES, SR, BEATS,
    FONT_ZH_SANS, FONT_COURIER, get_font, cl, prog, eo, lerp, wrap_zh,
    lp1, env_ad, write_wav, encode_video,
)
from illustrations import (
    draw_shutter_lens, draw_water_splash, draw_runner,
    draw_car_trails, draw_silky_water, draw_handheld_shake,
    draw_summary_split,
)

BG_DARK = (14, 16, 22)
WHITE = (246, 248, 252)
MUTED = (165, 174, 190)
ACCENT = (235, 190, 105)


def _make_bg():
    """深灰黑漸層背景＋柔和暗角（現行版乾淨基底）。"""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx = (xx - W * 0.5) / (W * 0.65)
    ny = (yy - H * 0.42) / (H * 0.55)
    r2 = nx * nx + ny * ny
    v = np.clip(1.0 - 0.42 * r2, 0.55, 1.05)
    rgb = np.zeros((H, W, 3), dtype=np.uint8)
    rgb[:, :, 0] = np.clip(22 * v, 0, 255)
    rgb[:, :, 1] = np.clip(26 * v, 0, 255)
    rgb[:, :, 2] = np.clip(36 * v, 0, 255)
    return Image.fromarray(rgb, "RGB").convert("RGBA")


def _build_duo_card(img_a, img_b, label_a, label_b, size=(840, 840)):
    """把兩個示意圖乾淨排成上下雙格（不混其他風格）。"""
    cw, ch = size
    out = Image.new("RGBA", (cw, ch), (18, 22, 32, 255))
    half_h = (ch - 18) // 2
    a = img_a.resize((cw, half_h), Image.LANCZOS)
    b = img_b.resize((cw, half_h), Image.LANCZOS)
    out.alpha_composite(a, (0, 0))
    out.alpha_composite(b, (0, half_h + 18))
    d = ImageDraw.Draw(out)
    f = get_font(FONT_ZH_SANS, 30)
    for txt, y0 in ((label_a, 18), (label_b, half_h + 36)):
        tw = d.textlength(txt, font=f)
        d.rounded_rectangle((20, y0, 20 + tw + 34, y0 + 48), radius=24, fill=(10, 12, 18, 185))
        d.text((37, y0 + 8), txt, font=f, fill=WHITE + (240,))
    return out


def _render_card_for_beat(idx, local_p):
    """回傳第 idx 段的 840x840 示意圖卡。"""
    sz = 840
    if idx == 0:
        # 開頭：相機快門緩緩微開，帶出問題
        return draw_shutter_lens(sz, sz, open_ratio=lerp(0.28, 0.65, eo(local_p)))
    if idx == 1:
        # 定義：快門「睜眼」開合一次
        open_r = 0.14 + 0.72 * math.sin(cl(local_p) * math.pi)
        return draw_shutter_lens(sz, sz, open_ratio=open_r)
    if idx == 2:
        # 快門快：水花凍結＋跑步的人停在半空
        a = draw_water_splash(sz, 411, phase=local_p)
        b = draw_runner(sz, 411, phase=local_p)
        return _build_duo_card(a, b, "噴起的水花", "跑步的人")
    if idx == 3:
        # 快門慢：車燈光線＋流水成絲
        a = draw_car_trails(sz, 411, phase=local_p)
        b = draw_silky_water(sz, 411, phase=local_p)
        return _build_duo_card(a, b, "車燈變光線", "流水變成絲")
    if idx == 4:
        # 手持手震糊掉
        return draw_handheld_shake(sz, sz, phase=local_p)
    # 結語：凍結 vs 動感
    return draw_summary_split(sz, sz, phase=local_p)


def _draw_scene(bg_base, idx, t, local_p):
    """單一場景：慢推示意圖卡＋底部字卡。"""
    frame = bg_base.copy()
    card = _render_card_for_beat(idx, local_p)

    # 慢推（Ken Burns 1.00 -> 1.075）並裁切在 840x840 視窗內
    zoom = lerp(1.00, 1.075, local_p)
    zw, zh = int(card.width * zoom), int(card.height * zoom)
    zoomed = card.resize((zw, zh), Image.BILINEAR)
    ox = (zw - card.width) // 2
    oy = (zh - card.height) // 2
    cropped = zoomed.crop((ox, oy, ox + card.width, oy + card.height))

    # 圓角遮罩
    mask = Image.new("L", cropped.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, cropped.width, cropped.height), radius=30, fill=255)
    cropped.putalpha(mask)

    cx, cy = W // 2, 795
    frame.alpha_composite(cropped, (cx - cropped.width // 2, cy - cropped.height // 2))

    # 外框細線
    d = ImageDraw.Draw(frame)
    d.rounded_rectangle(
        (cx - cropped.width // 2, cy - cropped.height // 2,
         cx + cropped.width // 2, cy + cropped.height // 2),
        radius=30,
        outline=(255, 255, 255, 48),
        width=2,
    )

    # 每段上方皆顯示相機螢幕風格快門參數條（純數字＋保留「約」「通常」「經驗法則」）
    b = BEATS[idx]
    lcd_x0, lcd_y0, lcd_x1, lcd_y1 = 120, 210, W - 120, 336
    d.rounded_rectangle(
        (lcd_x0, lcd_y0, lcd_x1, lcd_y1),
        radius=20, fill=(10, 12, 18, 255), outline=ACCENT + (165,), width=2,
    )
    # 模擬相機螢幕左角小燈號
    d.ellipse((lcd_x0 + 26, lcd_y0 + 24, lcd_x0 + 40, lcd_y0 + 38), fill=ACCENT + (255,))
    f_lcd = get_font(FONT_COURIER, 42)
    f_note = get_font(FONT_ZH_SANS, 26)
    lcd_txt = b["cam_lcd"]
    note_txt = b["cam_note"]
    d.text(((W - d.textlength(lcd_txt, font=f_lcd)) / 2, lcd_y0 + 18), lcd_txt, font=f_lcd, fill=ACCENT + (255,))
    d.text(((W - d.textlength(note_txt, font=f_note)) / 2, lcd_y0 + 78), note_txt, font=f_note, fill=MUTED + (245,))

    # 底部字卡
    f_sub = get_font(FONT_ZH_SANS, 46)
    lines = wrap_zh(b["zh"], f_sub, 890, d)
    line_h = 64
    box_h = len(lines) * line_h + (76 if "zh2" in b else 42)
    box_y0 = 1300
    d.rounded_rectangle(
        (64, box_y0, W - 64, box_y0 + box_h),
        radius=26,
        fill=(10, 12, 18, 215),
        outline=(255, 255, 255, 42),
        width=2,
    )

    # 標出關鍵字位置
    zh = b["zh"]
    mark = [False] * len(zh)
    for h in b.get("hl", []):
        k = zh.find(h)
        if k >= 0:
            for j in range(k, k + len(h)):
                mark[j] = True

    y = box_y0 + 22
    pos = 0
    for L in lines:
        x = (W - d.textlength(L, font=f_sub)) / 2
        for ch in L:
            col = ACCENT if (pos < len(mark) and mark[pos]) else WHITE
            d.text((x, y), ch, font=f_sub, fill=col + (255,))
            x += d.textlength(ch, font=f_sub)
            pos += 1
        y += line_h

    if "zh2" in b:
        f2 = get_font(FONT_ZH_SANS, 34)
        z2 = b["zh2"]
        d.text(((W - d.textlength(z2, font=f2)) / 2, y + 8), z2, font=f2, fill=ACCENT + (255,))

    return frame


def _draw_chrome(frame, t):
    d = ImageDraw.Draw(frame)
    f = get_font(FONT_ZH_SANS, 28)
    d.text((64, 108), "攝影小技巧｜快門速度", font=f, fill=MUTED + (220,))
    brand = "@jimframe"
    d.text((W - 64 - d.textlength(brand, font=f), 108), brand, font=f, fill=WHITE + (225,))
    # 細進度條
    d.rectangle((64, 158, W - 64, 162), fill=(255, 255, 255, 32))
    pw = int((W - 128) * cl(t / DUR))
    d.rectangle((64, 158, 64 + pw, 162), fill=ACCENT + (235,))


def build_audio_s0(wav_path):
    """S0 柔和底墊＋輕快門點擊音（無配音）。"""
    L = int(DUR * SR)
    t = np.arange(L) / SR
    out = np.zeros(L, dtype=np.float64)
    rng = np.random.default_rng(10)

    # 柔和環境和弦底墊（Cadd9 輕柔 sine）
    for freq, amp in [(130.81, 0.08), (196.0, 0.06), (261.63, 0.05), (293.66, 0.035), (329.63, 0.04)]:
        out += np.sin(2 * np.pi * freq * t) * amp * (0.85 + 0.15 * np.sin(2 * np.pi * 0.22 * t))
    fade = np.minimum(1.0, t / 0.5) * np.minimum(1.0, (DUR - t) / 0.8)
    out *= fade

    # 每場切換給一聲乾淨輕快門聲
    for b in BEATS:
        ts = b["t0"]
        n = int(0.055 * SR)
        click = lp1(rng.standard_normal(n), 0.35) * env_ad(n, 0.001, 0.012) * 0.55
        idx = int(ts * SR)
        seg = click[:max(0, L - idx)]
        out[idx:idx + len(seg)] += seg

    write_wav(wav_path, out)


def render_s0(out_mp4, tmp_wav):
    print("[S0] 合成音訊...")
    build_audio_s0(tmp_wav)
    bg_base = _make_bg()
    fade_d = 0.55

    def frames():
        for fi in range(N_FRAMES):
            t = fi / FPS
            # 找出目前段落
            idx = 0
            for i, b in enumerate(BEATS):
                if b["t0"] <= t < b["t1"]:
                    idx = i
                    break
            else:
                idx = len(BEATS) - 1

            b = BEATS[idx]
            lp_cur = prog(t, b["t0"], b["t1"])
            cur = _draw_scene(bg_base, idx, t, lp_cur)

            # 與前一段平滑淡入淡出（現行版標準轉場）
            if idx > 0 and (t - b["t0"]) < fade_d:
                alpha = eo((t - b["t0"]) / fade_d)
                prev = _draw_scene(bg_base, idx - 1, t, 1.0)
                cur = Image.blend(prev, cur, alpha)

            _draw_chrome(cur, t)
            yield cur

    print(f"[S0] 渲染影片 ({N_FRAMES} 格) -> {out_mp4}")
    encode_video(frames(), tmp_wav, out_mp4)
    print("[S0] 完成！")
