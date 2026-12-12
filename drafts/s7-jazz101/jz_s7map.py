"""爵士101 試驗｜S7 復古海報印刷｜聖誕到跨年，台北聽爵士三個地方
python3 jz_s7.py still T out.jpg   /  python3 jz_s7.py video START END > raw (bgr24 1080x1920@30)
出處：國家兩廳院 OPENTIX《2026臺北爵士大樂隊聖誕音樂會》(2026/12/23 國家音樂廳)；
台北藍調官網 bluenotetaipei.com 2026/12 行事曆（12/24 21:00 聖誕特演 泡泡公主四重奏；12/31 21:40 跨年 烏野薫四重奏）。整理 2026-12-12。
"""
import sys, math
import numpy as np, cv2, cairocffi as cairo
sys.path.insert(0, '/home/claude/work/osm')
from s7mapmod import MapScene
MAPS = {1: MapScene('/home/claude/work/osm/nch_*.osm', target_way='1052759775', roads=('中山南路',), boost=1.3, off0=(-80, -260)),
        2: MapScene('/home/claude/work/osm/bn_*.osm', target_pt=(25.02141, 121.52767), roads=('羅斯福路三段', '羅斯福路二段', '羅斯福路四段', '羅斯福路'))}
MAPEND = {1: 3.6, 2: 99}
PIN = {1: ("國家音樂廳", "中山南路 21-1 號"), 2: ("台北藍調 4F", "羅斯福路三段 171 號")}
RNAME = {1: "中山南路", 2: "羅斯福路"}

W, H, FPS = 1080, 1920, 30
DUR = 27.3
T = [0.0, 4.69, 13.35, 17.89, 24.03]  # scene starts (line start - 0.25s)
SUBS = [  # (start, end, zh, en)
    (0.0, 4.6, "聖誕到跨年，在台北聽爵士，三個地方先記下來", "Christmas to New Year’s: 3 places for jazz in Taipei"),
    (4.94, 8.3, "第一，12 月 23 日，國家音樂廳", "One: Dec 23, National Concert Hall"),
    (8.4, 13.3, "臺北爵士大樂隊的聖誕音樂會，大樂團配上人聲合唱", "Taipei Jazz Orchestra’s Christmas concert, big band with a vocal choir"),
    (13.6, 17.8, "第二，平安夜晚上九點，台北藍調的聖誕特演", "Two: Christmas Eve, 9 pm, Blue Note Taipei’s Christmas show"),
    (18.14, 24.0, "第三，跨年夜，一樣在台北藍調，九點四十分開演，用爵士倒數", "Three: New Year’s Eve at Blue Note Taipei, 9:40 pm, count down with jazz"),
    (24.28, 27.3, "分享給想一起跨年的朋友", "Share this with a friend to ring in the New Year with"),
]
CJK = "Noto Sans CJK TC"; SERIF = "Noto Serif CJK TC"
PAPER = np.array([214, 232, 241], np.float32) / 255        # #F1E8D6 (BGR)
PINK = np.array([176, 72, 255], np.float32) / 255           # #FF48B0
BLUE = np.array([191, 120, 0], np.float32) / 255            # #0078BF
CP = (1, 0.28, 0.69, 1); CB = (0, 0.47, 0.75, 1); CPAPER = (0.945, 0.91, 0.84, 1)
rng = np.random.default_rng(3)
GRAIN = [(rng.random((H, W)) * 70 + 185).astype(np.uint8) for _ in range(3)]

def eo(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def eb(x):
    x = min(max(x, 0), 1); c = 1.70158; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

def text(ctx, s, x, y, size, fam=CJK, bold=False, col=CB, align="l", sp=0):
    ctx.select_font_face(fam, 0, 1 if bold else 0); ctx.set_font_size(size)
    ws = [ctx.text_extents(c)[4] + sp for c in s] if sp else None
    tw = (sum(ws) - sp) if sp else ctx.text_extents(s)[4]
    if align == "c": x -= tw / 2
    elif align == "r": x -= tw
    ctx.set_source_rgba(*col)
    if sp:
        for c, w in zip(s, ws): ctx.move_to(x, y); ctx.show_text(c); x += w
    else: ctx.move_to(x, y); ctx.show_text(s)
    return tw

def mask_surface():
    s = cairo.ImageSurface(cairo.FORMAT_A8, W, H); c = cairo.Context(s); c.set_source_rgba(0, 0, 0, 1); return s, c
def surf_mask(s):
    s.flush(); st = s.get_stride(); a = np.ndarray((H, st), np.uint8, s.get_data())[:, :W]; return a.copy()

# ---------- illustrations: each returns (pink_ctx_fn, blue_ctx_fn) drawn into A8 masks ----------
def star(c, cx, cy, r, k=5, inner=0.45, rot=-math.pi/2):
    for i in range(2 * k):
        rr = r if i % 2 == 0 else r * inner; a = rot + i * math.pi / k
        (c.move_to if i == 0 else c.line_to)(cx + rr * math.cos(a), cy + rr * math.sin(a))
    c.close_path(); c.fill()

def sax(c, x, y, s, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(46)
    c.move_to(0, -300); c.curve_to(10, -120, 0, 60, 20, 170); c.stroke()            # body
    c.set_line_width(70); c.move_to(20, 170); c.curve_to(30, 260, 140, 270, 170, 170); c.stroke()  # bow
    c.save(); c.translate(185, 120); c.rotate(-0.35)
    c.move_to(-40, 60); c.line_to(40, 60); c.line_to(80, -90); c.line_to(-80, -90); c.close_path(); c.fill(); c.restore()  # bell
    c.set_line_width(14); c.move_to(0, -300); c.curve_to(-30, -360, -90, -350, -120, -330); c.stroke()  # neck
    c.restore()

def trumpet(c, x, y, s, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(30)
    c.move_to(-330, 0); c.line_to(150, 0); c.stroke()                      # lead pipe
    c.move_to(-200, 0); c.curve_to(-200, 110, 120, 110, 120, 40); c.stroke() # lower loop
    c.move_to(150, -26); c.curve_to(250, -30, 300, -110, 340, -130); c.line_to(340, 130)
    c.curve_to(300, 110, 250, 30, 150, 26); c.close_path(); c.fill()        # bell
    c.rectangle(-370, -14, 40, 28); c.fill()                                 # mouthpiece
    c.restore()

def trumpet_valves(c, x, y, s, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for i in range(3):
        c.rectangle(-110 + i * 62, -120, 38, 150); c.fill(); c.rectangle(-116 + i * 62, -150, 50, 22); c.fill()
    c.restore()

def sax_keys(c, x, y, s, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for i in range(6): c.arc(-26, -230 + i * 62, 17, 0, 6.3); c.fill()
    c.restore()

def hall(c, cx, base, w):  # stylised palace-roof concert hall
    c.move_to(cx - w * .62, base - 380); c.curve_to(cx - w * .4, base - 400, cx - w * .2, base - 520, cx, base - 560)
    c.curve_to(cx + w * .2, base - 520, cx + w * .4, base - 400, cx + w * .62, base - 380); c.close_path(); c.fill()
    c.rectangle(cx - w * .5, base - 380, w, 26); c.fill()

def hall_cols(c, cx, base, w):
    for i in range(7):
        x = cx - w * .45 + i * w * .9 / 6; c.rectangle(x - 16, base - 350, 32, 330); c.fill()
    c.rectangle(cx - w * .55, base - 20, w * 1.1, 24); c.fill()

def tree(c, cx, top, h):
    for i in range(3):
        y0 = top + i * h * .26; ww = h * (.32 + i * .14)
        c.move_to(cx, y0); c.line_to(cx + ww, y0 + h * .38); c.line_to(cx - ww, y0 + h * .38); c.close_path(); c.fill()
    c.rectangle(cx - 30, top + h * .9, 60, h * .14); c.fill()

def keys(c, x0, y0, w, h, n=14):
    kw = w / n
    c.rectangle(x0, y0, w, h); c.fill()
    for i in range(n):  # white gaps
        pass

def keys_black(c, x0, y0, w, h, n=14):
    kw = w / n
    for i in range(n):
        if i % 7 in (2, 6): continue
        c.rectangle(x0 + (i + 1) * kw - kw * .3, y0, kw * .6, h * .6); c.fill()

def tower(c, cx, base, scale):
    s = scale
    c.rectangle(cx - 70 * s, base - 120 * s, 140 * s, 120 * s); c.fill()
    for i in range(8):
        y = base - 120 * s - (i + 1) * 70 * s
        c.move_to(cx - 52 * s, y + 70 * s); c.line_to(cx - 64 * s, y); c.line_to(cx + 64 * s, y); c.line_to(cx + 52 * s, y + 70 * s); c.close_path(); c.fill()
    top = base - 120 * s - 8 * 70 * s
    c.rectangle(cx - 30 * s, top - 60 * s, 60 * s, 60 * s); c.fill()
    c.rectangle(cx - 6 * s, top - 200 * s, 12 * s, 140 * s); c.fill()

def firework(c, cx, cy, r, p, n=16):
    if p <= 0: return
    rr = r * eo(p); a = max(0, 1 - max(0, p - .6) / .4)
    for i in range(n):
        ang = i * 2 * math.pi / n
        for k in range(3):
            d = rr * (0.45 + k * 0.27); c.arc(cx + d * math.cos(ang), cy + d * math.sin(ang), (9 - k * 2) * a, 0, 6.3); c.fill()

def scene_layers(si, t):
    """returns pink mask, blue mask for scene si at local time t"""
    sp, cp = mask_surface(); sb, cb = mask_surface()
    if si == 0:
        cp.arc(540, 820, 360, 0, 6.3); cp.fill()
        sway = math.sin(t * 2.4) * 0.05
        trumpet(cb, 540, 840, 1.25, -0.28 + sway)
        for i, (x, y, r) in enumerate([(170, 520, 34), (900, 470, 26), (860, 1180, 40), (210, 1130, 22), (760, 350, 18)]):
            tw = 0.75 + 0.25 * math.sin(t * 5 + i * 1.7); star(cb, x, y, r * tw)
        trumpet_valves(cp, 540, 840, 1.25, -0.28 + sway)
    elif si == 1:
        hall(cp, 540, 1180, 820); hall_cols(cb, 540, 1180, 640)
        # big band: stands rising row by row
        for row in range(3):
            pr = eo((t - 3.9 - row * 0.35) / 0.4)
            for k in range(6):
                x = 220 + k * 128; y = 1270 + row * 50 - (1 - pr) * 60
                if pr > 0: cb.rectangle(x - 34, y, 68, 34 * pr); cb.fill()
        if t > 6.4:  # choir heads pop (11.16 abs -> ~6.5 local)
            for k in range(9):
                pk = eb((t - 6.4 - k * 0.07) / 0.3)
                if pk > 0: cp.arc(160 + k * 95, 1228, 24 * min(pk, 1.2), 0, 6.3); cp.fill()
        for i in range(6):  # floating notes
            yy = 1100 - ((t * 60 + i * 140) % 700); x = 150 + i * 150 + math.sin(t + i) * 20
            cp.arc(x, yy, 14, 0, 6.3); cp.fill(); cp.rectangle(x + 10, yy - 60, 5, 60); cp.fill()
    elif si == 2:
        tree(cp, 540, 430, 700)
        star(cb, 540, 420, 70 + 6 * math.sin(t * 6))
        keys(cb, 120, 1260, 840, 160); keys_black(cp, 120, 1260, 840, 160)
        for i in range(26):  # snow
            x = (i * 157 + 40) % 1000 + 40; y = (i * 97 + t * 90) % 900 + 300
            cb.arc(x, y, 7, 0, 6.3); cb.fill()
    elif si == 3:
        tower(cb, 540, 1330, 1.05)
        for i, (x, y, r, d) in enumerate([(300, 560, 170, 0.6), (800, 560, 190, 1.4), (560, 440, 130, 2.4), (250, 860, 120, 3.4), (840, 800, 150, 4.3)]):
            p = ((t - d) % 2.6) / 1.3 if t > d else 0
            firework(cp if i % 2 == 0 else cb, x, y, r, min(p, 1.0))
        cp.rectangle(0, 1330, W, 40); cp.fill()
    else:
        cp.arc(540, 760, 300, 0, 6.3); cp.fill()
        c = cb; c.save(); c.translate(540, 760); c.rotate(-0.4 + 0.06 * math.sin(t * 3))  # paper plane (share)
        c.move_to(-200, 20); c.line_to(220, -120); c.line_to(40, 150); c.close_path(); c.fill()
        c.restore()
        cp.save(); cp.translate(540, 760); cp.rotate(-0.4 + 0.06 * math.sin(t * 3)); cp.set_operator(cairo.OPERATOR_CLEAR)
        cp.move_to(-200, 20); cp.line_to(220, -120); cp.line_to(30, 60); cp.close_path(); cp.fill(); cp.restore()
        for i in range(3):
            pk = eo((t - 0.4 - i * 0.25) / 0.4)
            cb.arc(250 - i * 60, 940 + i * 30, 14 * pk, 0, 6.3); cb.fill()
    return surf_mask(sp), surf_mask(sb)

def ink(base, m, col, a=0.95):
    k = (m.astype(np.float32) / 255 * a)[:, :, None]; return base * (1 - k * (1 - col))

def reveal(m, p):  # print in from top
    if p >= 1: return m
    cut = int(H * p); m = m.copy(); m[cut:] = 0; return m

def shift(m, dx, dy):
    return cv2.warpAffine(m, np.float32([[1, 0, dx], [0, 1, dy]]), (W, H))

HEAD = [("", "", ""), ("01", "12.23 WED", "國家音樂廳"), ("02", "12.24 THU · 21:00", "台北藍調"), ("03", "12.31 THU · 21:40", "台北藍調")]
TITLE = ["", "臺北爵士大樂隊 聖誕音樂會", "聖誕特演", "跨年場 · 用爵士倒數"]
SRC = ["", "資料：OPENTIX（國家兩廳院）", "資料：台北藍調官網", "資料：台北藍調官網"]

def frame(tt, fi):
    si = max(i for i, s in enumerate(T) if tt >= s); t = tt - T[si]
    onmap = si in MAPS and t < MAPEND[si]; pin = rlab = None
    if onmap:
        M = MAPS[si]; m_p, m_b, pin, rlab = M.masks(t, grow_at=0.8)
        pm = np.zeros((H, W), np.uint8); bm = np.zeros((H, W), np.uint8)
        pm[M.MY:M.MY + M.MH] = m_p; bm[M.MY:M.MY + M.MH] = m_b; rt = t
    else:
        pm, bm = scene_layers(si, t); rt = t - MAPEND[si] if si in MAPS else t
    g = GRAIN[fi % 3]
    pm = cv2.multiply(pm, g, scale=1/255); bm = cv2.multiply(bm, g, scale=1/255)
    br = math.sin(tt * 2.1)
    pm = shift(reveal(pm, eo(rt / 0.45)), 4 + 2 * br, 3); bm = shift(reveal(bm, eo((rt - 0.3) / 0.45)), -3 - 2 * br, -2)
    base = np.ones((H, W, 3), np.float32) * PAPER
    base = ink(base, pm, PINK); base = ink(base, bm, BLUE)
    img = (np.clip(base, 0, 1) * 255).astype(np.uint8)
    a = bytearray(np.dstack([img, np.full((H, W), 255, np.uint8)]).tobytes())
    s = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    # frame lines + header
    c.set_source_rgba(*CB); c.set_line_width(4)
    c.move_to(60, 70); c.line_to(W - 60, 70); c.stroke(); c.move_to(60, 1600); c.line_to(W - 60, 1600); c.stroke()
    text(c, "爵士101  ·  JAZZ 101", 60, 52, 26, CJK, True, CB)
    text(c, "TAIPEI · 2026", W - 60, 52, 26, "Anton", False, CP, "r", 4)
    sp = 2 + 10 * eo((t - 0.6) / 0.9)
    if si == 0:
        text(c, "TAIPEI JAZZ", W / 2 + 4, 250, 150, "Anton", False, CP, "c", sp)
        text(c, "TAIPEI JAZZ", W / 2, 246, 150, "Anton", False, CB[:3] + (0.92,), "c", sp)
        text(c, "聖誕 → 跨年", W / 2, 1420, 104, SERIF, True, CB, "c")
        k = eo((t - 1.6) / 0.5)
        if k > 0: text(c, "三個地方先記下來", W / 2, 1545, 60, SERIF, True, CP[:3] + (k,), "c")
    elif si < 4:
        num, date, place = HEAD[si]
        text(c, num, 60 + 4, 300 + 4, 230, "Anton", False, CP)
        text(c, num, 60, 300, 230, "Anton", False, CB)
        k = eo((t - 0.4) / 0.5)
        text(c, date, W - 60 + (1 - k) * 200, 175, 64, "Anton", False, CB[:3] + (k,), "r", 3)
        text(c, place, W - 60 + (1 - k) * 200, 280, 92, SERIF, True, CP[:3] + (k,), "r")
        if onmap:
            k = eb((t - 2.2) / 0.4)
            if k > 0:
                px, py = pin; lx, ly = min(px + 40, W - 470), py - 210
                c.set_source_rgba(*CB); c.set_line_width(4); c.move_to(px, py); c.line_to(lx + 20, ly + 98); c.stroke()
                c.arc(px, py, 10, 0, 6.3); c.fill()
                ph_ = (t * 1.2) % 1; c.set_source_rgba(*CP[:3], 1 - ph_); c.set_line_width(5); c.arc(px, py, 14 + 30 * ph_, 0, 6.3); c.stroke()
                c.save(); c.translate(lx, ly); c.scale(min(k, 1.05), min(k, 1.05))
                c.set_source_rgba(*CB); c.rectangle(0, -10, 430, 108); c.fill(); c.set_source_rgba(*CP); c.rectangle(0, -10, 14, 108); c.fill()
                text(c, PIN[si][0], 34, 42, 44, CJK, True, CPAPER); text(c, PIN[si][1], 34, 84, 28, CJK, False, CPAPER); c.restore()
            k2 = eo((t - 1.4) / 0.5)
            if k2 > 0 and rlab:
                c.set_source_rgba(*CPAPER[:3], 0.9 * k2); c.rectangle(rlab[0] - 12, rlab[1] - 58, 200, 56); c.fill()
                text(c, RNAME[si], rlab[0], rlab[1] - 16, 38, SERIF, True, CB[:3] + (k2,))
            c.set_source_rgba(*CPAPER); c.rectangle(0, 1480, W, 160); c.fill()
        kt = eo((t - (3.5 if si == 1 else 0.9)) / 0.5)
        if kt > 0: text(c, TITLE[si], W / 2, 1560, 70 if si == 1 else 80, SERIF, True, CB[:3] + (kt,), "c")
        if si == 1 and t > 6.4:
            kk = eb((t - 6.4) / 0.35); c.save(); c.translate(W / 2, 1462); c.scale(min(kk, 1.1), min(kk, 1.1))
            c.set_source_rgba(*CP); c.rectangle(-220, -40, 440, 56); c.fill()
            text(c, "大樂團 × 人聲合唱", 0, 2, 38, CJK, True, CPAPER, "c"); c.restore()
        if si == 3 and t > 3.0:  # countdown digits
            cnt = max(0, 10 - int((t - 3.0) * 3.4))
            text(c, f"{cnt:02d}", W - 70, 1250, 120, "Anton", False, CP, "r")
        if onmap: text(c, "地圖資料 © OpenStreetMap contributors（ODbL）・示意圖", 60, 1628, 20, CJK, False, CB[:3] + (0.8,))
        else: text(c, SRC[si] + "，12/12 整理，出發前再看官方公告", W - 60, 1628, 20, CJK, False, CB[:3] + (0.8,), "r")
    else:
        k = eo((t - 0.2) / 0.5)
        text(c, "分享給", W / 2, 1300, 90, SERIF, True, CB[:3] + (k,), "c")
        text(c, "想一起跨年的朋友", W / 2, 1430, 104, SERIF, True, CP[:3] + (k,), "c")
        text(c, "@jazz101tw", W / 2, 1545, 44, "Anton", False, CB, "c", 4)
    # subtitle band
    c.set_source_rgba(*CP); c.rectangle(0, 1640, W, 280); c.fill()
    for st, en, zh, eng in SUBS:
        if st - 0.1 <= tt < en:
            text(c, zh, W / 2, 1735, 42 if len(zh) <= 20 else 36, CJK, True, CPAPER, "c")
            text(c, eng, W / 2, 1800, 27, "Inter", False, CPAPER[:3] + (0.88,), "c")
            break
    s.flush()
    return np.ndarray((H, W, 4), np.uint8, s.get_data())[:, :, :3].copy()

if __name__ == "__main__":
    if sys.argv[1] == "still":
        ts = [float(x) for x in sys.argv[2].split(",")]
        ims = [cv2.resize(frame(t, int(t * FPS)), (360, 640)) for t in ts]
        cols = 4; rows = (len(ims) + cols - 1) // cols
        board = np.full((rows * 640, cols * 360, 3), 255, np.uint8)
        for i, im in enumerate(ims): board[(i // cols) * 640:(i // cols + 1) * 640, (i % cols) * 360:(i % cols + 1) * 360] = im
        cv2.imwrite(sys.argv[3], board)
        if len(ts) == 1: cv2.imwrite(sys.argv[3].replace(".jpg", "_full.jpg"), frame(ts[0], 0))
    else:
        a, b = int(sys.argv[2]), int(sys.argv[3])
        for fi in range(a, b): sys.stdout.buffer.write(frame(fi / FPS, fi).tobytes())
