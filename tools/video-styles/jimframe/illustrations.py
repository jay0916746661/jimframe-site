"""純圖示與簡單動畫繪製模組（不用照片、不用網路圖片）。"""
import math
import random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter


def _ss_canvas(w, h, bg=(0, 0, 0, 0), scale=2):
    im = Image.new("RGBA", (w * scale, h * scale), bg)
    return im, ImageDraw.Draw(im), scale


def _down(im, w, h):
    return im.resize((w, h), Image.LANCZOS)


# ---------- 1. 相機快門開合（「睜眼」） ----------
def draw_shutter_lens(w, h, open_ratio=0.5, bg=(18, 22, 34, 255), accent=(235, 185, 95), ring_col=(220, 226, 238)):
    """相機鏡頭＋6 片六角光圈葉片開合示意圖，open_ratio ∈ [0.08, 0.92]。"""
    im, d, s = _ss_canvas(w, h, bg)
    cx, cy = w * s // 2, h * s // 2
    R = int(min(w, h) * 0.39 * s)

    # 相機機身輪廓（簡潔幾何）
    bw, bh = int(R * 2.55), int(R * 1.75)
    bx0, by0 = cx - bw // 2, cy - bh // 2 + int(R * 0.08)
    d.rounded_rectangle(
        (bx0, by0, bx0 + bw, by0 + bh),
        radius=int(28 * s),
        fill=(32, 36, 48, 255),
        outline=ring_col + (110,),
        width=int(4 * s),
    )
    # 頂部軍艦部＋快門按鈕
    d.rounded_rectangle(
        (cx - int(R * 0.65), by0 - int(R * 0.28), cx + int(R * 0.65), by0 + int(R * 0.12)),
        radius=int(18 * s),
        fill=(38, 43, 56, 255),
        outline=ring_col + (110,),
        width=int(4 * s),
    )
    # 快門鈕（右側）
    btn_x = bx0 + bw - int(R * 0.48)
    d.rounded_rectangle(
        (btn_x - int(22 * s), by0 - int(22 * s), btn_x + int(22 * s), by0 + int(4 * s)),
        radius=int(8 * s),
        fill=accent + (255,),
    )

    # 外層鏡頭環
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(22, 25, 34, 255), outline=ring_col + (210,), width=int(6 * s))
    R2 = int(R * 0.84)
    d.ellipse((cx - R2, cy - R2, cx + R2, cy + R2), fill=(14, 16, 22, 255), outline=accent + (180,), width=int(3 * s))

    # 內部透光底（象徵「睜眼」進光）
    R_in = int(R * 0.76)
    glow_a = int(70 + 180 * open_ratio)
    d.ellipse((cx - R_in, cy - R_in, cx + R_in, cy + R_in), fill=(24, 34, 56, 255))
    inner_r = max(int(8 * s), int(R_in * (0.14 + 0.78 * open_ratio)))
    d.ellipse(
        (cx - inner_r, cy - inner_r, cx + inner_r, cy + inner_r),
        fill=(accent[0], accent[1], accent[2], glow_a),
    )
    # 瞳孔高光（睜眼意象）
    if open_ratio > 0.25:
        hl_r = max(int(6 * s), int(inner_r * 0.24))
        d.ellipse(
            (cx - int(inner_r * 0.38) - hl_r, cy - int(inner_r * 0.38) - hl_r,
             cx - int(inner_r * 0.38) + hl_r, cy - int(inner_r * 0.38) + hl_r),
            fill=(255, 255, 255, int(220 * open_ratio)),
        )

    # 6 片快門葉片（由外圓向內開口遮蔽）
    n_blades = 6
    hole_r = R_in * (0.08 + 0.84 * open_ratio)
    mask_layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    md = ImageDraw.Draw(mask_layer)
    for k in range(n_blades):
        a0 = k * (2 * math.pi / n_blades) + open_ratio * 0.45
        a1 = a0 + (2 * math.pi / n_blades) * 1.02
        p_out0 = (cx + R_in * 1.04 * math.cos(a0), cy + R_in * 1.04 * math.sin(a0))
        p_out1 = (cx + R_in * 1.04 * math.cos(a1), cy + R_in * 1.04 * math.sin(a1))
        p_in1 = (cx + hole_r * math.cos(a1 - 0.32), cy + hole_r * math.sin(a1 - 0.32))
        p_in0 = (cx + hole_r * math.cos(a0 - 0.32), cy + hole_r * math.sin(a0 - 0.32))
        shade = 34 + (k % 2) * 12
        md.polygon([p_out0, p_out1, p_in1, p_in0], fill=(shade, shade + 4, shade + 12, 245), outline=(195, 204, 220, 140))

    # 把葉片裁切在鏡頭內圈裡
    circle_mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(circle_mask).ellipse((cx - R_in, cy - R_in, cx + R_in, cy + R_in), fill=255)
    im.paste(mask_layer, (0, 0), circle_mask)

    # 再補一圈內框線讓邊緣俐落
    d.ellipse((cx - R_in, cy - R_in, cx + R_in, cy + R_in), outline=ring_col + (210,), width=int(4 * s))

    return _down(im, w, h)


# ---------- 2. 快門快：水花凍結 ----------
def draw_water_splash(w, h, phase=0.5, bg=(18, 28, 44, 255), water_col=(115, 210, 255), accent=(255, 255, 255)):
    """皇冠水花＋懸浮水珠凍結在半空。"""
    im, d, s = _ss_canvas(w, h, bg)
    cx, base_y = w * s // 2, int(h * 0.72 * s)
    rad_x = int(w * 0.30 * s)

    # 水面漣漪
    for k, mult in enumerate([1.25, 0.92, 0.62]):
        rx = int(rad_x * mult)
        ry = int(rx * 0.24)
        a = 150 - k * 35
        d.ellipse((cx - rx, base_y - ry, cx + rx, base_y + ry), outline=water_col + (a,), width=int(4 * s))

    # 皇冠水花主體（多瓣向上噴濺）
    crown_pts = []
    n_peaks = 7
    for i in range(n_peaks * 2 + 1):
        u = i / (n_peaks * 2)
        ang = math.pi * (0.12 + 0.76 * u)
        is_peak = (i % 2 == 1)
        x = cx - math.cos(ang) * rad_x * (1.05 if is_peak else 0.72)
        peak_h = (0.34 + 0.16 * math.sin(u * math.pi)) * h * s
        y = base_y - (peak_h if is_peak else peak_h * 0.36)
        crown_pts.append((x, y))
    crown_pts.append((cx + rad_x * 0.86, base_y + int(12 * s)))
    crown_pts.append((cx - rad_x * 0.86, base_y + int(12 * s)))
    d.polygon(crown_pts, fill=water_col + (215,), outline=accent + (235,))

    # 內部亮面
    inner_pts = [(cx + (px - cx) * 0.65, base_y + (py - base_y) * 0.62) for px, py in crown_pts]
    d.polygon(inner_pts, fill=(195, 240, 255, 175))

    # 懸浮在半空的水珠（微微定格感，隨 phase 有極輕微的進場展開）
    rng = random.Random(11)
    spread = 0.75 + 0.25 * min(1.0, phase * 1.4)
    for _ in range(18):
        ang = rng.uniform(math.pi * 0.14, math.pi * 0.86)
        dist = rng.uniform(0.38, 0.72) * min(w, h) * 0.58 * s * spread
        dx = cx - math.cos(ang) * dist * 1.15
        dy = base_y - math.sin(ang) * dist * 1.12 - int(24 * s)
        dr = int(rng.uniform(7, 17) * s)
        d.ellipse((dx - dr, dy - dr, dx + dr, dy + dr), fill=water_col + (245,), outline=accent + (240,), width=int(2 * s))
        # 水珠高光點
        hr = max(2, dr // 3)
        d.ellipse((dx - dr * 0.35 - hr, dy - dr * 0.35 - hr, dx - dr * 0.35 + hr, dy - dr * 0.35 + hr), fill=(255, 255, 255, 245))

    # 四角定格取景框（象徵快門瞬間凍結）
    m = int(28 * s)
    L = int(34 * s)
    bc = accent + (165,)
    bw = int(4 * s)
    for (x0, y0, sx, sy) in [
        (m, m, 1, 1), (w * s - m, m, -1, 1),
        (m, h * s - m, 1, -1), (w * s - m, h * s - m, -1, -1),
    ]:
        d.line((x0, y0, x0 + sx * L, y0), fill=bc, width=bw)
        d.line((x0, y0, x0, y0 + sy * L), fill=bc, width=bw)

    return _down(im, w, h)


# ---------- 3. 快門快：跑步的人停在半空 ----------
def draw_runner(w, h, phase=0.5, bg=(22, 24, 32, 255), fg=(245, 242, 232), accent=(235, 185, 95)):
    """騰空奔跑的人物剪影＋地面陰影，清楚表現「停在半空」。"""
    im, d, s = _ss_canvas(w, h, bg)
    cx, cy = w * s // 2, int(h * 0.46 * s)
    u = min(w, h) * s / 500.0

    # 地面線與懸空陰影
    gy = int(h * 0.78 * s)
    d.line((int(w * 0.12 * s), gy, int(w * 0.88 * s), gy), fill=fg + (110,), width=int(4 * s))
    # 離地陰影（明顯在腳下有一段距離）
    d.ellipse((cx - int(115 * u), gy - int(10 * u), cx + int(115 * u), gy + int(14 * u)), fill=(0, 0, 0, 110))

    # 騰空高度雙箭頭提示（象徵離地停在半空）
    ay0, ay1 = int(cy + 118 * u), gy - int(16 * u)
    ax = cx - int(145 * u)
    if ay1 > ay0 + 10:
        d.line((ax, ay0, ax, ay1), fill=accent + (210,), width=int(4 * u))
        d.polygon([(ax, ay0), (ax - int(10 * u), ay0 + int(14 * u)), (ax + int(10 * u), ay0 + int(14 * u))], fill=accent + (210,))
        d.polygon([(ax, ay1), (ax - int(10 * u), ay1 - int(14 * u)), (ax + int(10 * u), ay1 - int(14 * u))], fill=accent + (210,))

    # 跑步者幾何人物（頭、前傾軀幹、前後擺臂、騰空跨步雙腿）
    lift = int(math.sin(min(1.0, phase) * math.pi * 0.5) * 14 * u)
    ox, oy = cx, cy - lift

    def limb(p1, p2, width, col):
        d.line([p1, p2], fill=col, width=int(width))
        r = width / 2
        for px, py in (p1, p2):
            d.ellipse((px - r, py - r, px + r, py + r), fill=col)

    head = (ox + int(56 * u), oy - int(105 * u))
    hr = int(28 * u)
    d.ellipse((head[0] - hr, head[1] - hr, head[0] + hr, head[1] + hr), fill=fg + (255,))

    shoulder = (ox + int(28 * u), oy - int(62 * u))
    hip = (ox - int(22 * u), oy + int(18 * u))
    limb(shoulder, hip, 32 * u, fg + (255,))

    # 前臂與後臂
    elbow_f = (ox + int(78 * u), oy - int(26 * u))
    hand_f = (ox + int(118 * u), oy - int(58 * u))
    limb(shoulder, elbow_f, 18 * u, fg + (255,))
    limb(elbow_f, hand_f, 16 * u, fg + (255,))

    elbow_b = (ox - int(32 * u), oy - int(32 * u))
    hand_b = (ox - int(82 * u), oy - int(8 * u))
    limb(shoulder, elbow_b, 18 * u, fg + (210,))
    limb(elbow_b, hand_b, 16 * u, fg + (210,))

    # 前腿（抬膝騰空）與後腿（向後蹬離地）
    knee_f = (ox + int(54 * u), oy + int(46 * u))
    foot_f = (ox + int(96 * u), oy + int(104 * u))
    limb(hip, knee_f, 24 * u, fg + (255,))
    limb(knee_f, foot_f, 20 * u, fg + (255,))

    knee_b = (ox - int(88 * u), oy + int(62 * u))
    foot_b = (ox - int(138 * u), oy + int(98 * u))
    limb(hip, knee_b, 24 * u, fg + (225,))
    limb(knee_b, foot_b, 20 * u, fg + (225,))

    # 定格光圈準星
    d.ellipse((ox - int(175 * u), oy - int(155 * u), ox + int(175 * u), oy + int(155 * u)), outline=accent + (95,), width=int(3 * u))

    return _down(im, w, h)


# ---------- 4. 快門慢：車燈拉成光線 ----------
def draw_car_trails(w, h, phase=0.5, bg=(12, 15, 26, 255), red_col=(255, 72, 62), amber_col=(255, 210, 115)):
    """夜間道路長曝光：車尾紅燈與車頭暖光拉成流暢光軌。"""
    im, d, s = _ss_canvas(w, h, bg)
    W2, H2 = w * s, h * s
    vx, vy = int(W2 * 0.44), int(H2 * 0.34)  # 消失點

    # 遠景城市天際線剪影
    rng = random.Random(21)
    bx = 0
    while bx < W2:
        bw = int(rng.uniform(28, 72) * s)
        bh = int(rng.uniform(40, 125) * s)
        d.rectangle((bx, vy - bh, bx + bw - int(4 * s), vy + int(10 * s)), fill=(22, 27, 44, 255))
        bx += bw

    # 道路面
    d.polygon([(0, H2), (vx - int(40 * s), vy), (vx + int(55 * s), vy), (W2, H2)], fill=(18, 21, 32, 255))

    # 繪製發光光軌（紅線＋琥珀黃線，隨 phase 向前延伸流動）
    glow = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)

    def bezier_pts(p0, p1, p2, steps=42, t_max=1.0):
        pts = []
        for i in range(steps + 1):
            u = (i / steps) * t_max
            x = (1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u ** 2 * p2[0]
            y = (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u ** 2 * p2[1]
            pts.append((x, y))
        return pts

    grow = min(1.0, 0.35 + 0.65 * phase)
    # 紅燈光軌（右側車道）
    red_curves = [
        ((vx + int(18 * s), vy + int(8 * s)), (int(W2 * 0.68), int(H2 * 0.60)), (int(W2 * 0.96), int(H2 * 0.94)), 14),
        ((vx + int(28 * s), vy + int(10 * s)), (int(W2 * 0.78), int(H2 * 0.56)), (int(W2 * 1.02), int(H2 * 0.76)), 10),
        ((vx + int(10 * s), vy + int(12 * s)), (int(W2 * 0.56), int(H2 * 0.66)), (int(W2 * 0.72), int(H2 * 1.02)), 12),
    ]
    for p0, p1, p2, lw in red_curves:
        pts = bezier_pts(p0, p1, p2, t_max=grow)
        gd.line(pts, fill=red_col + (210,), width=int(lw * 2.2 * s), joint="curve")
        d.line(pts, fill=(255, 220, 210, 245), width=int(lw * 0.55 * s), joint="curve")

    # 暖白／琥珀頭燈光軌（左側車道）
    amber_curves = [
        ((vx - int(16 * s), vy + int(8 * s)), (int(W2 * 0.28), int(H2 * 0.62)), (int(W2 * 0.04), int(H2 * 0.92)), 12),
        ((vx - int(26 * s), vy + int(10 * s)), (int(W2 * 0.16), int(H2 * 0.58)), (int(-W2 * 0.02), int(H2 * 0.76)), 9),
    ]
    for p0, p1, p2, lw in amber_curves:
        pts = bezier_pts(p0, p1, p2, t_max=grow)
        gd.line(pts, fill=amber_col + (195,), width=int(lw * 2.0 * s), joint="curve")
        d.line(pts, fill=(255, 250, 232, 245), width=int(lw * 0.5 * s), joint="curve")

    glow = glow.filter(ImageFilter.GaussianBlur(int(10 * s)))
    im = Image.alpha_composite(im, glow)
    # 疊上銳利中心光芯
    d2 = ImageDraw.Draw(im)
    for p0, p1, p2, lw in red_curves:
        d2.line(bezier_pts(p0, p1, p2, t_max=grow), fill=(255, 235, 230, 240), width=int(lw * 0.45 * s), joint="curve")
    for p0, p1, p2, lw in amber_curves:
        d2.line(bezier_pts(p0, p1, p2, t_max=grow), fill=(255, 252, 240, 240), width=int(lw * 0.4 * s), joint="curve")

    return _down(im, w, h)


# ---------- 5. 快門慢：流水變成絲 ----------
def draw_silky_water(w, h, phase=0.5, bg=(18, 30, 38, 255), silk_col=(205, 238, 250), rock_col=(36, 46, 54)):
    """長曝光瀑布與溪流：岩石銳利、水流化成柔滑絲綢光帶。"""
    im, d, s = _ss_canvas(w, h, bg)
    W2, H2 = w * s, h * s

    # 兩側深色岩壁
    d.polygon([(0, 0), (int(W2 * 0.28), 0), (int(W2 * 0.22), H2), (0, H2)], fill=rock_col + (255,))
    d.polygon([(W2, 0), (int(W2 * 0.72), 0), (int(W2 * 0.78), H2), (W2, H2)], fill=rock_col + (255,))

    # 柔滑絲綢水流（多條正弦波柔化光帶）
    silk = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    sd = ImageDraw.Draw(silk)
    for k in range(14):
        u = k / 13.0
        x_base = W2 * (0.28 + 0.44 * u)
        pts = []
        for j in range(36):
            v = j / 35.0
            y = H2 * (0.04 + 0.84 * v)
            wobble = math.sin(v * 5.0 + k * 0.7 + phase * 3.0) * (12 * s)
            spread = (u - 0.5) * v * (85 * s)
            pts.append((x_base + wobble + spread, y))
        alpha = int(125 + 95 * math.sin(u * math.pi))
        sd.line(pts, fill=silk_col + (alpha,), width=int((10 + (k % 3) * 5) * s), joint="curve")

    # 底部水霧
    sd.ellipse((int(W2 * 0.14), int(H2 * 0.72), int(W2 * 0.86), int(H2 * 0.96)), fill=silk_col + (120,))
    silk_soft = silk.filter(ImageFilter.GaussianBlur(int(7 * s)))
    im = Image.alpha_composite(im, silk_soft)
    im = Image.alpha_composite(im, silk)

    # 前景幾塊清晰靜止的石頭（對比出「動的水變絲、靜的石頭仍銳利」）
    d2 = ImageDraw.Draw(im)
    rocks = [
        (0.24, 0.54, 0.11, 0.06),
        (0.74, 0.62, 0.13, 0.07),
        (0.46, 0.80, 0.12, 0.05),
    ]
    for rx, ry, rw, rh in rocks:
        x0, y0 = int((rx - rw) * W2), int((ry - rh) * H2)
        x1, y1 = int((rx + rw) * W2), int((ry + rh) * H2)
        d2.ellipse((x0, y0, x1, y1), fill=(26, 34, 42, 255), outline=(95, 112, 124, 180), width=int(3 * s))

    return _down(im, w, h)


# ---------- 6. 手持慢快門：手震糊掉 ----------
def draw_handheld_shake(w, h, phase=0.5, bg=(30, 18, 22, 255), fg=(245, 236, 224), warn=(242, 86, 72)):
    """手持相機抖動＋多重殘影模糊照片示意。"""
    im, d, s = _ss_canvas(w, h, bg)
    W2, H2 = w * s, h * s
    cx, cy = W2 // 2, int(H2 * 0.44)

    # 背景：一張明顯「手震重影糊掉」的示意相片（山＋太陽多重橫向殘影）
    pw, ph = int(W2 * 0.68), int(H2 * 0.44)
    px0, py0 = cx - pw // 2, int(H2 * 0.09)
    photo = Image.new("RGBA", (pw, ph), (28, 32, 44, 255))
    pd = ImageDraw.Draw(photo)
    # 疊 5 層橫向錯位殘影，清楚呈現「整張糊掉」
    shake_dx = math.sin(phase * 22.0) * (10 * s)
    for k, off in enumerate([-28, -14, 0, 14, 28]):
        a = 65 if off != 0 else 150
        ox = int(off * s + shake_dx * 0.4)
        # 建築/風景線條殘影
        pd.polygon(
            [(int(pw * 0.08) + ox, ph), (int(pw * 0.36) + ox, int(ph * 0.34)), (int(pw * 0.64) + ox, ph)],
            fill=(165, 178, 200, a),
        )
        pd.polygon(
            [(int(pw * 0.42) + ox, ph), (int(pw * 0.72) + ox, int(ph * 0.26)), (int(pw * 0.96) + ox, ph)],
            fill=(125, 142, 170, a),
        )
        sr = int(26 * s)
        pd.ellipse((int(pw * 0.72) + ox - sr, int(ph * 0.22) - sr, int(pw * 0.72) + ox + sr, int(ph * 0.22) + sr), fill=(255, 210, 130, a))
    photo = photo.filter(ImageFilter.GaussianBlur(int(5 * s)))
    im.alpha_composite(photo, (px0, py0))
    d.rectangle((px0, py0, px0 + pw, py0 + ph), outline=warn + (220,), width=int(5 * s))

    # 下方：晃動的相機圖示＋兩側震動波紋弧線
    cam_cx = cx + int(math.sin(phase * 28.0) * 14 * s)
    cam_cy = int(H2 * 0.72) + int(math.cos(phase * 21.0) * 6 * s)
    cw, ch = int(170 * s), int(105 * s)
    d.rounded_rectangle(
        (cam_cx - cw // 2, cam_cy - ch // 2, cam_cx + cw // 2, cam_cy + ch // 2),
        radius=int(18 * s),
        fill=fg + (245,),
        outline=warn + (255,),
        width=int(5 * s),
    )
    lr = int(34 * s)
    d.ellipse((cam_cx - lr, cam_cy - lr, cam_cx + lr, cam_cy + lr), fill=(32, 36, 48, 255), outline=warn + (235,), width=int(4 * s))

    # 兩側震動弧線（(( 📷 ))）
    for side in (-1, 1):
        for k in range(2):
            arc_r = int((cw * 0.62 + k * 28 * s))
            box = (cam_cx - arc_r, cam_cy - int(arc_r * 0.7), cam_cx + arc_r, cam_cy + int(arc_r * 0.7))
            start = -38 if side == 1 else 142
            end = 38 if side == 1 else 218
            d.arc(box, start=start, end=end, fill=warn + (235 - k * 65,), width=int(6 * s))

    return _down(im, w, h)


# ---------- 7. 結語雙圖示（凍結 vs 動感） ----------
def draw_summary_split(w, h, phase=0.5, bg=(18, 22, 32, 255), col_fast=(115, 210, 255), col_slow=(255, 130, 88)):
    """左右分割：左＝凍結水珠、右＝動感光軌。"""
    im, d, s = _ss_canvas(w, h, bg)
    W2, H2 = w * s, h * s
    mid = W2 // 2

    # 左半：凍結水滴＋菱形星芒
    lx, ly = W2 // 4, int(H2 * 0.46)
    dr = int(min(W2, H2) * 0.16)
    d.polygon([(lx, ly - int(dr * 1.45)), (lx - dr, ly + int(dr * 0.3)), (lx + dr, ly + int(dr * 0.3))], fill=col_fast + (230,))
    d.ellipse((lx - dr, ly - int(dr * 0.55), lx + dr, ly + int(dr * 1.25)), fill=col_fast + (230,))
    d.ellipse((lx - int(dr * 0.45), ly + int(dr * 0.05), lx - int(dr * 0.12), ly + int(dr * 0.42)), fill=(255, 255, 255, 230))
    # 凍結十字框
    d.rectangle((lx - int(dr * 1.7), ly - int(dr * 1.8), lx + int(dr * 1.7), ly + int(dr * 1.7)), outline=col_fast + (140,), width=int(4 * s))

    # 右半：動感流線光帶
    rx, ry = int(W2 * 0.75), int(H2 * 0.46)
    for k, dy in enumerate([-52, -16, 20, 56]):
        pts = []
        for j in range(24):
            u = j / 23.0
            x = rx - int(W2 * 0.18) + u * int(W2 * 0.36)
            y = ry + int(dy * s) + math.sin(u * 4.5 + k + phase * 4.0) * (14 * s)
            pts.append((x, y))
        d.line(pts, fill=col_slow + (235 - k * 25,), width=int((12 - k * 1.5) * s), joint="curve")

    # 中線
    d.line((mid, int(H2 * 0.14), mid, int(H2 * 0.86)), fill=(255, 255, 255, 80), width=int(3 * s))

    return _down(im, w, h)


# ---------- S2 拼貼雜誌風專用：紙張紋理、半色調網點、手剪白邊、紙膠帶 ----------
def make_paper_texture(w, h, seed=42):
    """程式生成真實米白紙張紋理（雜訊＋低頻紙漬＋紙張纖維線）。"""
    rng = np.random.default_rng(seed)
    # 基礎米白紙色 #F2ECE0
    base = np.zeros((h, w, 3), dtype=np.float32)
    base[:, :, 0] = 241
    base[:, :, 1] = 235
    base[:, :, 2] = 222

    # 低頻污漬與色差
    low = rng.normal(0, 1, (h // 32 + 2, w // 32 + 2)).astype(np.float32)
    low_img = Image.fromarray(np.clip(low * 35 + 128, 0, 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    low_arr = (np.array(low_img, dtype=np.float32) - 128.0) / 35.0
    base[:, :, 0] += low_arr * 5.5
    base[:, :, 1] += low_arr * 5.0
    base[:, :, 2] += low_arr * 6.5

    # 細顆粒紙紋
    grain = rng.normal(0, 4.2, (h, w, 1)).astype(np.float32)
    base += grain

    img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    d = ImageDraw.Draw(img)
    py_rng = random.Random(seed + 7)
    # 細微紙纖維與小斑點
    for _ in range(180):
        x = py_rng.randint(0, w - 1)
        y = py_rng.randint(0, h - 1)
        ln = py_rng.uniform(8, 34)
        ang = py_rng.uniform(0, math.pi * 2)
        d.line((x, y, x + math.cos(ang) * ln, y + math.sin(ang) * ln), fill=(165, 154, 136, py_rng.randint(22, 55)), width=1)
    for _ in range(90):
        x = py_rng.randint(0, w - 1)
        y = py_rng.randint(0, h - 1)
        r = py_rng.randint(1, 2)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(120, 110, 96, py_rng.randint(25, 60)))
    return img


def to_halftone(img, accent=None, dot_step=8):
    """將圖片轉成黑白或雙色印刷半色調網點（Halftone）＋影印顆粒。"""
    gray = img.convert("L")
    w, h = gray.size
    arr = np.array(gray, dtype=np.float32) / 255.0

    # 底紙米白
    out = Image.new("RGBA", (w, h), (244, 239, 228, 255))
    d = ImageDraw.Draw(out)

    ink_dark = (20, 20, 22, 255)
    for y in range(0, h, dot_step):
        for x in range(0, w, dot_step):
            val = arr[min(h - 1, y + dot_step // 2), min(w - 1, x + dot_step // 2)]
            # 越暗點越大
            darkness = 1.0 - val
            if darkness > 0.08:
                r = (dot_step * 0.56) * math.sqrt(darkness)
                cx = x + dot_step * 0.5
                cy = y + dot_step * 0.5
                col = accent + (235,) if (accent and 0.25 < darkness < 0.62) else ink_dark
                d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)

    # 疊一點點原圖高對比輪廓，讓剪報主體更清晰耐看
    tint = Image.new("RGBA", (w, h), (20, 20, 22, 0))
    edge = gray.filter(ImageFilter.FIND_EDGES)
    edge_a = np.array(edge, dtype=np.uint8)
    edge_a = np.where(edge_a > 55, np.minimum(180, edge_a), 0).astype(np.uint8)
    tint.putalpha(Image.fromarray(edge_a))
    out = Image.alpha_composite(out, tint)
    return out


def make_cutout(img, border=14, seed=0):
    """手剪白紙邊＋1px 灰邊＋淺陰影，呈現手工剪報貼片感。"""
    w, h = img.size
    pad = border + 24
    out = Image.new("RGBA", (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
    rng = random.Random(seed)

    # 略帶不規則手剪感的多邊形外框
    pts = []
    segs = 8
    x0, y0 = pad - border, pad - border
    x1, y1 = pad + w + border, pad + h + border
    for i in range(segs):
        pts.append((x0 + (x1 - x0) * i / segs + rng.uniform(-2.5, 2.5), y0 + rng.uniform(-2.5, 2.5)))
    for i in range(segs):
        pts.append((x1 + rng.uniform(-2.5, 2.5), y0 + (y1 - y0) * i / segs + rng.uniform(-2.5, 2.5)))
    for i in range(segs):
        pts.append((x1 - (x1 - x0) * i / segs + rng.uniform(-2.5, 2.5), y1 + rng.uniform(-2.5, 2.5)))
    for i in range(segs):
        pts.append((x0 + rng.uniform(-2.5, 2.5), y1 - (y1 - y0) * i / segs + rng.uniform(-2.5, 2.5)))

    # 淺陰影
    sh = Image.new("RGBA", out.size, (0, 0, 0, 0))
    sh_pts = [(px + 6, py + 8) for px, py in pts]
    ImageDraw.Draw(sh).polygon(sh_pts, fill=(18, 16, 14, 72))
    sh = sh.filter(ImageFilter.GaussianBlur(6))
    out = Image.alpha_composite(out, sh)

    # 白色剪紙底＋1px 灰邊
    d = ImageDraw.Draw(out)
    d.polygon(pts, fill=(250, 248, 243, 255), outline=(140, 135, 126, 200))
    out.alpha_composite(img.convert("RGBA"), (pad, pad))
    return out


def make_tape(w=150, h=42, angle=-14, tint=(236, 222, 174, 175)):
    """半透明紙膠帶貼條（兩端微鋸齒撕邊）。"""
    im = Image.new("RGBA", (w + 10, h + 10), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pts = [(6, 5), (w + 4, 5)]
    for y in range(8, h + 4, 7):
        pts.append((w + (2 if (y // 7) % 2 else 6), y))
    pts.append((w + 4, h + 5))
    pts.append((6, h + 5))
    for y in range(h + 2, 6, -7):
        pts.append(((8 if (y // 7) % 2 else 4), y))
    d.polygon(pts, fill=tint, outline=(195, 182, 140, 110))
    if abs(angle) > 0.1:
        im = im.rotate(angle, Image.BILINEAR, expand=True)
    return im
