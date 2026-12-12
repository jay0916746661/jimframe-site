#!/usr/bin/env python3
"""四種風格的試驗 Reel 引擎（video-style-library：S7 復古海報、S5 資訊圖解、S3 檔案紀錄片、S2 拼貼）。

  python3 render_styles.py episode.json --outdir out [--no-align] [--preview 1,6,12]

在 GitHub runner 上跑（reel-render.yml engine=styles）：ElevenLabs 配音 → faster-whisper 對時
→ PIL/numpy 逐格出畫面 → jzaudio 程式配樂＋音效 → 配音配樂版、人聲音效版，-14 LUFS → 驗收。
一集只用一種風格（episode["style"]），不混。episode 格式見 README.md。
"""
import argparse, json, math, os, random, re, subprocess, sys
from pathlib import Path
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import render_reel as base      # 配音、抓圖、驗收

cv2.setNumThreads(0)
W, H, FPS = 1080, 1920, 30
LEAD, TAIL = 0.35, 1.3

# ---------------------------------------------------------------- 字型
CJK = {"black": "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc",
       "bold": "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
       "reg": "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
       "serif": "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"}
LAT = {k: str(HERE / "fonts" / f) for k, f in
       [("deco", "Limelight-Regular.ttf"), ("bebas", "BebasNeue-Regular.ttf"),
        ("anton", "Anton-Regular.ttf"), ("type", "SpecialElite-Regular.ttf")]}
_fc = {}


def F(kind, size):
    key = (kind, size)
    if key in _fc: return _fc[key]
    if kind in LAT:
        f = ImageFont.truetype(LAT[kind], size)
    else:
        path = CJK.get(kind, CJK["bold"])
        if not os.path.exists(path):
            path = next((p for p in CJK.values() if os.path.exists(p)), None)
        f = None
        for idx in (2, 0):   # ttc 第 3 個是 TC
            try:
                f = ImageFont.truetype(path, size, index=idx); break
            except Exception:
                pass
    _fc[key] = f
    return f


def is_cjk(s): return bool(re.search(r"[㐀-鿿]", s))


def wrap(text, font, maxw):
    """中文按字、英文按詞斷行；避免標點落行首。"""
    d = ImageDraw.Draw(Image.new("L", (8, 8)))
    tokens = re.findall(r"[A-Za-z0-9'’.\-/$%]+|\s+|.", text)
    lines, cur = [], ""
    for tk in tokens:
        trial = cur + tk
        if d.textlength(trial, font=font) <= maxw or not cur.strip():
            cur = trial
        else:
            if tk in "，。、！？；：」』）,.!?;:" and cur:
                cur += tk; continue
            lines.append(cur.strip()); cur = tk.lstrip()
    if cur.strip(): lines.append(cur.strip())
    return lines


def text_size(t, f):
    d = ImageDraw.Draw(Image.new("L", (8, 8)))
    b = d.textbbox((0, 0), t, font=f)
    return b[2] - b[0], b[3] - b[1], b


def draw_text(d, xy, t, f, fill, anchor="la", spacing=0):
    if spacing:
        x, y = xy
        total = sum(d.textlength(c, font=f) for c in t) + spacing * (len(t) - 1)
        if anchor[0] == "m": x -= total / 2
        elif anchor[0] == "r": x -= total
        for c in t:
            d.text((x, y), c, font=f, fill=fill, anchor="l" + anchor[1])
            x += d.textlength(c, font=f) + spacing
    else:
        d.text(xy, t, font=f, fill=fill, anchor=anchor)


def fit_font(t, kind, size, maxw, minsize=40):
    while size > minsize and text_size(t, F(kind, size))[0] > maxw:
        size -= 4
    return F(kind, size)


def fit_lines(t, kind, size, maxw, maxlines=3, minsize=48):
    while size > minsize:
        f = F(kind, size); ls = wrap(t, f, maxw)
        if len(ls) <= maxlines and all(text_size(x, f)[0] <= maxw for x in ls): return f, ls
        size -= 6
    f = F(kind, minsize); return f, wrap(t, f, maxw)[:maxlines]


def brand_font(t, size):
    return F("bold", int(size * .8)) if is_cjk(t) else F("bebas", size)


def hexc(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def ease_io(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)


# ---------------------------------------------------------------- 對時
def align(lines, voice, dur, lang, no_align):
    weights = [max(1, len(l["say"])) for l in lines]
    total = sum(weights); cum = [sum(weights[:i]) / total for i in range(len(lines) + 1)]
    times = [c * dur for c in cum]
    if not no_align:
        try:
            from faster_whisper import WhisperModel
            model = WhisperModel(os.environ.get("WHISPER_MODEL", "small"), device="cpu", compute_type="int8")
            pcm = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(voice), "-ar", "16000", "-ac", "1",
                                  "-f", "f32le", "-"], capture_output=True, check=True).stdout
            segs, _ = model.transcribe(np.frombuffer(pcm, dtype=np.float32), language=lang, word_timestamps=True)
            pts, n = [], 0
            for s in segs:
                for w in (s.words or []):
                    k = len(re.sub(r"\W", "", w.word))
                    if not k: continue
                    pts.append((n, w.start)); n += k; pts.append((n, w.end))
            if n > 4:
                ref = sum(len(re.sub(r"\W", "", l["say"])) for l in lines)
                cumc = [0]
                for l in lines: cumc.append(cumc[-1] + len(re.sub(r"\W", "", l["say"])))
                def t_at(c):
                    target = c / ref * n
                    for (a, ta), (b, tb) in zip(pts, pts[1:]):
                        if a <= target <= b:
                            return ta if b == a else ta + (tb - ta) * (target - a) / (b - a)
                    return pts[-1][1]
                times = [0.0] + [t_at(c) for c in cumc[1:-1]] + [dur]
        except Exception as e:
            print("對時失敗，改用字數比例：", e, flush=True)
    spans = []
    for i in range(len(lines)):
        st = max(0.0, times[i] - (0.22 if i else 0))
        spans.append([st, times[i + 1] - 0.22 if i + 1 < len(lines) else dur])
    for i in range(len(spans) - 1): spans[i][1] = spans[i + 1][0]
    return spans


# ---------------------------------------------------------------- 腳本解析
def parse_line(line, i, n, ep):
    """依句子自動判斷畫面類型與大字；line 裡有 kind/big/small/opts 時以它為準。"""
    say = line["say"]; L = dict(line)
    zh_quiz = re.findall(r"([ABC])[，,]\s*([^。.]+)[。.]", say)
    if "kind" not in L:
        if i == 0: L["kind"] = "hook"
        elif len(zh_quiz) >= 3: L["kind"] = "quiz"
        elif re.match(r"^(答案|The answer)", say): L["kind"] = "answer"
        elif i == n - 1: L["kind"] = "outro"
        else: L["kind"] = "item"
    if L["kind"] == "quiz" and "opts" not in L:
        L["opts"] = [o[1].strip() for o in zh_quiz[:3]]
    if L["kind"] == "answer" and "ans" not in L:
        m = re.search(r"([ABC])", say); L["ans"] = m.group(1) if m else "B"
    if "big" not in L and L["kind"] == "outro":
        sents = [x for x in re.split(r"(?<=[。？！?!.])", say) if x.strip()]
        last = sents[-1].strip().rstrip("。.") if sents else say
        if len(last) <= 16 or (not is_cjk(last) and len(last) <= 40): L["big"] = last
    if "big" not in L:
        s = re.sub(r"^(第[一二三四五]|First|Second|Third)[，,]\s*", "", say)
        yr = re.search(r"(1[0-9]{3}|20[0-9]{2})", s)
        parts = re.split(r"[，,。.：:？?！!]", s)
        first = parts[0].strip()
        if L["kind"] == "item" and yr and len(first) > 8: L["big"] = yr.group(1)
        elif is_cjk(first): L["big"] = first if len(first) <= 14 else first[:13] + "…"
        else:
            if len(first) <= 42: L["big"] = first
            else:
                cut = first[:42].rsplit(" ", 1)[0]
                L["big"] = cut.rstrip(" ,;:") + "…"
        rest = s[len(parts[0]):].lstrip("，,：: ")
        L.setdefault("small", rest.rstrip("。. ")[:44])
    return L


# ---------------------------------------------------------------- 共用：字幕
def caption_lines(L, ep):
    main = L.get("zh") if ep.get("lang", "zh") == "zh" else L.get("en")
    sub = L.get("en") if ep.get("lang", "zh") == "zh" else L.get("zh")
    return main or "", sub or ""


# ================================================================ S7 復古海報印刷
class S7:
    """米色紙＋2–3 色油墨，各色版各一張遮罩，以相乘疊印、輕微錯版、一版一版『印』上來。"""
    def __init__(s, ep, imgs):
        s.ep = ep; pal = ep.get("palette") or {}
        s.paper = np.array(hexc(pal.get("paper", "#F3EAD6")), np.float32) / 255
        s.inks = [np.array(hexc(c), np.float32) / 255 for c in pal.get("inks", ["#FF48B0", "#0078BF"])]
        rng = np.random.default_rng(3)
        s.grain = [(1 - rng.random((H // 2, W // 2), dtype=np.float32) * .09) for _ in range(3)]
        s.grain = [cv2.resize(g, (W, H), interpolation=cv2.INTER_NEAREST) for g in s.grain]
        fib = rng.random((H // 4, W // 4), dtype=np.float32)
        fib = cv2.GaussianBlur(fib, (0, 0), 1.2); fib = cv2.resize(fib, (W, H))
        s.paperimg = (s.paper[None, None, :] * (0.94 + 0.06 * fib[..., None])).astype(np.float32)
        s.imgs = imgs

    def motif(s, d, cx, cy, r, ink):
        """頻道小圖示（程式畫，不用圖檔）。"""
        m = s.ep.get("motif", "record")
        if m == "record":
            for k in range(6): d.ellipse([cx - r + k * r // 7, cy - r + k * r // 7, cx + r - k * r // 7, cy + r - k * r // 7], outline=255, width=6)
            d.ellipse([cx - r // 3, cy - r // 3, cx + r // 3, cy + r // 3], fill=255)
        elif m == "cup":
            d.rounded_rectangle([cx - r, cy - r * .2, cx + r * .7, cy + r], 40, fill=255)
            d.arc([cx + r * .4, cy, cx + r * 1.1, cy + r * .7], -90, 90, fill=255, width=22)
            for k in (-1, 0, 1):
                x = cx - r * .15 + k * r * .4
                d.arc([x - 30, cy - r * 1.1, x + 30, cy - r * .55], 90, 270, fill=255, width=12)
                d.arc([x - 30, cy - r * .85, x + 30, cy - r * .3], -90, 90, fill=255, width=12)
        elif m == "frame":
            d.rectangle([cx - r, cy - r * .8, cx + r, cy + r * .8], outline=255, width=26)
            d.polygon([(cx - r + 40, cy + r * .6), (cx - r * .2, cy - r * .2), (cx + r * .3, cy + r * .35), (cx + r * .55, cy + r * .1), (cx + r - 40, cy + r * .6)], fill=255)
            d.ellipse([cx + r * .35, cy - r * .55, cx + r * .7, cy - r * .2], fill=255)
        elif m == "camera":
            d.rounded_rectangle([cx - r, cy - r * .55, cx + r, cy + r * .7], 36, fill=255)
            d.rectangle([cx - r * .45, cy - r * .8, cx + r * .1, cy - r * .5], fill=255)
            d.ellipse([cx - r * .48, cy - r * .4, cx + r * .48, cy + r * .56], fill=0)
            d.ellipse([cx - r * .33, cy - r * .25, cx + r * .33, cy + r * .41], fill=255)

    def masks(s, L, idx, total):
        """回傳 [ink0 遮罩, ink1 遮罩, (ink2)]，L 模式 0–255。"""
        mk = [Image.new("L", (W, H), 0) for _ in s.inks]
        A = ImageDraw.Draw(mk[0]); B = ImageDraw.Draw(mk[1])
        kind = L["kind"]; cjk = s.ep.get("lang", "zh") == "zh"
        # 外框：雙線海報框
        B.rectangle([40, 40, W - 40, H - 40], outline=255, width=8)
        B.rectangle([62, 62, W - 62, H - 62], outline=255, width=3)
        # 頂部品牌列
        draw_text(B, (W // 2, 128), s.ep.get("brand", "").upper(), brand_font(s.ep.get("brand", ""), 46), 255, "mm", spacing=8)
        B.line([(140, 166), (W - 140, 166)], fill=255, width=3)
        # 放射光芒（Art Deco）——淡網點
        if kind in ("hook", "outro", "answer"):
            cx, cy = W // 2, 980
            ray = Image.new("L", (W, H), 0); R = ImageDraw.Draw(ray)
            for k in range(36):
                if k % 2: continue
                a0, a1 = k * 10, k * 10 + 10
                R.pieslice([cx - 1400, cy - 1400, cx + 1400, cy + 1400], a0, a1, fill=255)
            dots = np.zeros((H, W), np.uint8); dots[::14, ::14] = 255
            dots = cv2.dilate(dots, np.ones((5, 5), np.uint8))
            ray = np.minimum(np.array(ray), dots)
            mk[1] = Image.fromarray(np.maximum(np.array(mk[1]), ray)); B = ImageDraw.Draw(mk[1])
        title = s.ep["title"]
        if kind == "hook":
            f, ls = fit_lines(title, "black" if cjk else "anton", 150, W - 200, 2)
            y = 300 if len(ls) > 1 else 360
            for ln in ls[:3]:
                A.text((W // 2, y), ln, font=f, fill=255, anchor="mt"); y += f.size + 30
            A.ellipse([W // 2 - 300, 760, W // 2 + 300, 1360], fill=255)
            s.motif(B, W // 2, 1060, 210, 1)
            hole = Image.new("L", (W, H), 0); s.motif(ImageDraw.Draw(hole), W // 2, 1060, 210, 1)
            mk[0] = Image.fromarray(np.where(np.array(hole) > 0, 0, np.array(mk[0])).astype(np.uint8))
            A = ImageDraw.Draw(mk[0])
            tag = s.ep.get("tag", "")
            if tag:
                A.rectangle([W // 2 - 260, 1420, W // 2 + 260, 1500], fill=255)
                B2 = Image.new("L", (W, H), 0)
                draw_text(ImageDraw.Draw(B2), (W // 2, 1460), tag, F("bold" if is_cjk(tag) else "bebas", 50), 255, "mm")
                mk[0] = Image.fromarray(np.where(np.array(B2) > 0, 0, np.array(mk[0])).astype(np.uint8))
                A = ImageDraw.Draw(mk[0])
        elif kind == "item":
            num = L.get("n")
            if num:
                draw_text(A, (150, 230), str(num), F("deco", 520), 255, "lt")
                B.line([(150, 860), (W - 150, 860)], fill=255, width=6)
            else:
                s.motif(A, W - 270, 420, 150, 1)
            big = L["big"]
            fb, bls = fit_lines(big, "black" if is_cjk(big) else "anton", 190 if num else 170, W - 220, 2)
            yy = 920 if num else 680
            for ln in bls:
                B.text((W // 2, yy), ln, font=fb, fill=255, anchor="mt"); yy += fb.size + 24
            sm = L.get("small", "")
            if sm:
                fs = F("bold" if is_cjk(sm) else "bebas", 60)
                for ln in wrap(sm, fs, W - 260)[:3]:
                    A.text((W // 2, yy + 40), ln, font=fs, fill=255, anchor="mt"); yy += 84
            # 底部裝飾：三道粗線
            for k in range(3):
                A.rectangle([140 + k * 0, 1360 + k * 34, W - 140, 1372 + k * 34], fill=255)
        elif kind in ("quiz", "answer"):
            q = s.ep.get("question", title)
            fq, qls = fit_lines(q, "black" if is_cjk(q) else "anton", 100, W - 200, 3)
            y = 240
            for ln in qls:
                A.text((W // 2, y), ln, font=fq, fill=255, anchor="mt"); y += fq.size + 18
            opts = s.ep.get("opts") or L.get("opts") or ["", "", ""]
            ans = L.get("ans") if kind == "answer" else None
            for k, o in enumerate(opts[:3]):
                y0 = 640 + k * 230
                letter = "ABC"[k]
                if ans == letter:
                    A.rounded_rectangle([130, y0, W - 130, y0 + 190], 24, fill=255)
                else:
                    B.rounded_rectangle([130, y0, W - 130, y0 + 190], 24, outline=255, width=8)
                B.ellipse([170, y0 + 35, 290, y0 + 155], fill=255)
                tmp = Image.new("L", (W, H), 0); TD = ImageDraw.Draw(tmp)
                draw_text(TD, (230, y0 + 95), letter, F("anton", 84), 255, "mm")
                mk[1] = Image.fromarray(np.where(np.array(tmp) > 0, 0, np.array(mk[1])).astype(np.uint8)); B = ImageDraw.Draw(mk[1])
                fo = fit_font(o, "black" if is_cjk(o) else "anton", 84, W - 520)
                if ans == letter:
                    tmp = Image.new("L", (W, H), 0); draw_text(ImageDraw.Draw(tmp), (330, y0 + 95), o, fo, 255, "lm")
                    mk[0] = Image.fromarray(np.where(np.array(tmp) > 0, 0, np.array(mk[0])).astype(np.uint8)); A = ImageDraw.Draw(mk[0])
                else:
                    draw_text(B, (330, y0 + 95), o, fo, 255, "lm")
            if ans:
                st = Image.new("L", (520, 220), 0); SD = ImageDraw.Draw(st)
                SD.rounded_rectangle([6, 6, 514, 214], 20, outline=255, width=12)
                draw_text(SD, (260, 112), ("答案 " if cjk else "ANSWER ") + ans, F("black" if cjk else "anton", 110), 255, "mm")
                st = st.rotate(-9, expand=True, resample=Image.BICUBIC)
                mk[1].paste(255, (W - st.width - 90, 1290), st)
        elif kind == "outro":
            s.motif(A, W // 2, 560, 170, 1)
            big = L["big"]
            fb, ols = fit_lines(big, "black" if is_cjk(big) else "anton", 130, W - 220, 3)
            y = 850
            for ln in ols:
                B.text((W // 2, y), ln, font=fb, fill=255, anchor="mt"); y += fb.size + 26
            if s.ep.get("handle"): draw_text(A, (W // 2, 1330), "@" + s.ep.get("handle", ""), F("bebas", 80), 255, "mm", spacing=6)
        # 下緣色帶＋雙語字幕（字是紙色＝挖空）
        main, sub = caption_lines(L, s.ep)
        band = Image.new("L", (W, H), 0); BD = ImageDraw.Draw(band)
        fm = F("bold", 54) if is_cjk(main) else F("bebas", 64)
        mls = wrap(main, fm, W - 200)[:3]
        fsb = F("reg", 34) if is_cjk(sub) else F("bold", 32)
        sls = wrap(sub, fsb, W - 220)[:2] if sub else []
        hh = len(mls) * (fm.size + 14) + len(sls) * (fsb.size + 10) + 70
        y0 = H - 110 - hh
        BD.rectangle([62, y0, W - 62, H - 110], fill=255)
        knock = Image.new("L", (W, H), 0); KD = ImageDraw.Draw(knock)
        y = y0 + 35
        for ln in mls: KD.text((W // 2, y), ln, font=fm, fill=255, anchor="mt"); y += fm.size + 14
        for ln in sls: KD.text((W // 2, y + 4), ln, font=fsb, fill=255, anchor="mt"); y += fsb.size + 10
        bandarr = np.where(np.array(knock) > 0, 0, np.array(band))
        mk[1] = Image.fromarray(np.maximum(np.array(mk[1]), bandarr).astype(np.uint8))
        mk[0] = Image.fromarray(np.where(np.array(band) > 0, 0, np.array(mk[0])).astype(np.uint8))
        # 色版邊緣做一點油墨毛邊
        out = []
        for m in mk:
            a = np.array(m).astype(np.float32) / 255
            a = cv2.GaussianBlur(a, (0, 0), 0.8)
            out.append(a)
        if len(s.inks) > 2:   # 第三色：大字陰影
            sh = np.roll(np.roll(out[1], 10, 0), 10, 1) * (1 - out[1])
            out = [out[0], out[1], sh * 0.9]
        return out

    def compose(s, ms, t, offs):
        img = s.paperimg.copy()
        for k, (m, ink) in enumerate(zip(ms, s.inks)):
            dx, dy = offs[k]
            if dx or dy:
                M = np.float32([[1, 0, dx], [0, 1, dy]])
                m = cv2.warpAffine(m, M, (W, H), borderValue=0)
            img *= (1 - m[..., None] * (1 - ink[None, None, :]) * .96)
        img *= s.grain[int(t * 12) % 3][..., None]
        return img

    def scene(s, L, idx, total):
        ms = s.masks(L, idx, total)
        def frame(lt, dur, t):
            amp = 4
            offs = [(round(amp * math.sin(t * 1.3)), round(amp * math.cos(t * 1.1))),
                    (-round(amp * math.sin(t * 1.3 + 1)), 0), (0, 0)]
            # 印上來：先藍（ink1），再粉（ink0），每版 0.35 秒由上往下
            reveal = [min(1, max(0, (lt - .3) / .35)), min(1, max(0, lt / .35)), min(1, max(0, (lt - .5) / .35))]
            mm = []
            for k, m in enumerate(ms):
                r = reveal[k] if k < 3 else 1
                if r < 1:
                    cut = int(H * ease(r)); m = m.copy(); m[cut:] = 0
                mm.append(m)
            img = s.compose(mm, t, offs)
            z = 1 + 0.025 * ease_io(lt / max(dur, 1))
            if z > 1.001:
                img = cv2.resize(img, None, fx=z, fy=z, interpolation=cv2.INTER_LINEAR)
                y0 = (img.shape[0] - H) // 2; x0 = (img.shape[1] - W) // 2
                img = img[y0:y0 + H, x0:x0 + W]
            return (np.clip(img, 0, 1) * 255).astype(np.uint8)
        return frame


# ================================================================ S5 資訊圖解
class S5:
    """扁平向量＋嚴格網格＋固定 4 色；元素依序長出、清單逐項累積。"""
    def __init__(s, ep, imgs):
        s.ep = ep; pal = ep.get("palette") or {}
        s.bg = hexc(pal.get("bg", "#F4F1EA"))
        s.c = [hexc(c) for c in pal.get("colors", ["#1B2A49", "#EF6F53", "#2A9D8F", "#E9C46A"])]
        s.items_seen = []

    def grid(s, d):
        for x in range(90, W, 150): d.line([(x, 0), (x, H)], fill=tuple(int(v * .96) for v in s.bg), width=2)
        for y in range(60, H, 150): d.line([(0, y), (W, y)], fill=tuple(int(v * .96) for v in s.bg), width=2)

    def scene(s, L, idx, total):
        kind = L["kind"]; ep = s.ep; navy, coral, teal, mus = s.c
        cjk = ep.get("lang", "zh") == "zh"
        base_img = Image.new("RGB", (W, H), s.bg); d = ImageDraw.Draw(base_img); s.grid(d)
        d.rectangle([0, 0, W, 150], fill=navy)
        draw_text(d, (90, 75), ep.get("brand", ""), F("bold", 44), s.bg, "lm")
        draw_text(d, (W - 90, 75), f"{idx + 1:02d}/{total:02d}", F("bebas", 56), mus, "rm")
        main, sub = caption_lines(L, ep)
        if kind == "item" and L.get("n"): s.items_seen.append(L)
        seen = list(s.items_seen)

        def cap(dd, a):
            if a <= 0: return
            fm = F("bold", 52) if is_cjk(main) else F("bold", 54)
            mls = wrap(main, fm, W - 200)[:3]
            fsb = F("reg", 32)
            sls = wrap(sub, fsb, W - 220)[:2] if sub else []
            hh = len(mls) * (fm.size + 12) + len(sls) * (fsb.size + 8) + 60
            y0 = H - 120 - hh
            dd.rounded_rectangle([70, y0, W - 70, H - 120], 26, fill=navy)
            y = y0 + 30
            for ln in mls: dd.text((W // 2, y), ln, font=fm, fill=(255, 255, 255), anchor="mt"); y += fm.size + 12
            for ln in sls: dd.text((W // 2, y + 4), ln, font=fsb, fill=mus, anchor="mt"); y += fsb.size + 8

        def frame(lt, dur, t):
            img = base_img.copy(); dd = ImageDraw.Draw(img)
            if kind == "hook":
                f, ls = fit_lines(ep["title"], "black" if cjk else "anton", 130, W - 180, 3)
                for k, ln in enumerate(ls[:3]):
                    a = ease((lt - .1 - k * .15) / .4)
                    dd.text((90 - 60 * (1 - a), 300 + k * (f.size + 20)), ln, font=f, fill=navy if a > .02 else s.bg, anchor="lt")
                # 小圖表：四根長條
                hs = [.45, .75, .55, 1.0]
                for k, hgt in enumerate(hs):
                    a = ease((lt - .4 - k * .12) / .5)
                    x = 150 + k * 210; top = 1380 - int(560 * hgt * a)
                    dd.rectangle([x, top, x + 150, 1380], fill=s.c[k])
                dd.line([(110, 1382), (W - 110, 1382)], fill=navy, width=8)
                tag = ep.get("tag", "")
                if tag:
                    a = ease((lt - .8) / .4)
                    dd.rounded_rectangle([90, 760, 90 + int(600 * a) + 1, 850], 45, fill=coral)
                    if a > .9: draw_text(dd, (130, 805), tag, F("bold", 46), (255, 255, 255), "lm")
            elif kind == "item":
                num = L.get("n")
                # 左側已出現的清單
                for k, it in enumerate(seen[:-1] if num else seen):
                    y = 210 + k * 96
                    dd.ellipse([90, y, 160, y + 70], fill=s.c[(it["n"] - 1) % 4])
                    draw_text(dd, (125, y + 35), str(it["n"]), F("anton", 44), (255, 255, 255), "mm")
                    draw_text(dd, (185, y + 35), it["big"], F("bold", 44) if is_cjk(it["big"]) else F("bebas", 52), navy, "lm")
                top = 210 + max(0, len(seen) - 1) * 96 + 60 if num else 300
                col = s.c[((num or 1) - 1) % 4]
                a = ease(lt / .45)
                cardh = 640
                x1 = 90 + int((W - 180) * a)
                dd.rounded_rectangle([90, top, max(x1, 120), top + cardh], 36, fill=col)
                if a > .6:
                    if num:
                        dd.ellipse([140, top + 60, 300, top + 220], fill=(255, 255, 255))
                        draw_text(dd, (220, top + 140), str(num), F("anton", 110), col, "mm")
                    big = L["big"]
                    fb, bls = fit_lines(big, "black" if is_cjk(big) else "anton", 140, W - 520 if num else W - 300, 2)
                    for k2, ln in enumerate(bls):
                        draw_text(dd, (340 if num else 150, top + 140 + (k2 - (len(bls) - 1) / 2) * (fb.size + 10)), ln, fb, (255, 255, 255), "lm")
                    sm = L.get("small", "")
                    fs = F("bold", 58) if is_cjk(sm) else F("bold", 54)
                    yy = top + 300
                    for ln in wrap(sm, fs, W - 320)[:3]:
                        dd.text((150, yy), ln, font=fs, fill=(255, 255, 255), anchor="lt"); yy += 80
                    # 進度條
                    b = ease((lt - .5) / .8)
                    dd.rounded_rectangle([150, top + cardh - 80, W - 150, top + cardh - 50], 15, fill=tuple(int(v * .75) for v in col))
                    dd.rounded_rectangle([150, top + cardh - 80, 150 + int((W - 300) * b) + 1, top + cardh - 50], 15, fill=(255, 255, 255))
            elif kind in ("quiz", "answer"):
                q = ep.get("question", ep["title"])
                fq, qls = fit_lines(q, "black" if is_cjk(q) else "anton", 92, W - 180, 4)
                y = 230
                for ln in qls:
                    dd.text((90, y), ln, font=fq, fill=navy, anchor="lt"); y += fq.size + 16
                opts = ep.get("opts") or L.get("opts") or ["", "", ""]
                ans = L.get("ans") if kind == "answer" else None
                for k, o in enumerate(opts[:3]):
                    y0 = 700 + k * 230
                    a = ease((lt - k * .25) / .4) if kind == "quiz" else 1
                    letter = "ABC"[k]
                    full = W - 180
                    if ans:
                        frac = 1.0 if letter == ans else .35
                        g = ease(lt / .7)
                        wbar = int(full * (.88 + (frac - .88) * g))
                        col = teal if letter == ans else tuple(int(v * .82) for v in s.bg)
                    else:
                        wbar = int(full * .88 * a); col = s.c[k + 1] if k < 3 else coral
                    dd.rounded_rectangle([90, y0, 90 + max(wbar, 40), y0 + 170], 28, fill=col)
                    draw_text(dd, (150, y0 + 85), letter, F("anton", 90), (255, 255, 255), "mm")
                    fo = fit_font(o, "black" if is_cjk(o) else "anton", 76, W - 400)
                    if a > .5: draw_text(dd, (230, y0 + 85), o, fo, (255, 255, 255) if (wbar > 700) else navy, "lm")
                    if ans == letter and lt > .7:
                        cx, cy = W - 170, y0 + 85
                        dd.ellipse([cx - 60, cy - 60, cx + 60, cy + 60], fill=(255, 255, 255))
                        dd.line([(cx - 30, cy), (cx - 8, cy + 25), (cx + 32, cy - 25)], fill=teal, width=14)
            elif kind == "outro":
                big = L["big"]
                fb, ols = fit_lines(big, "black" if is_cjk(big) else "anton", 120, W - 180, 3)
                y = 420
                for k, ln in enumerate(ols):
                    a = ease((lt - k * .15) / .4)
                    if a > .05: dd.text((90, y), ln, font=fb, fill=navy, anchor="lt")
                    y += fb.size + 24
                for k in range(4):
                    a = ease((lt - .3 - k * .1) / .4)
                    dd.rectangle([90 + k * 230, 1000, 90 + k * 230 + int(200 * a), 1060], fill=s.c[k])
                if ep.get("handle"): draw_text(dd, (90, 1200), "@" + ep.get("handle", ""), F("bebas", 90), coral, "lm")
            cap(dd, 1)
            return np.asarray(img)
        return frame


# ================================================================ S3 檔案紀錄片・2.5D 視差
class S3:
    def __init__(s, ep, imgs):
        s.ep = ep; s.imgs = imgs; s.keys = list(imgs.keys())
        rng = np.random.default_rng(5)
        s.grain = [rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32) for _ in range(4)]
        s.grain = [cv2.resize(g, (W, H)) for g in s.grain]
        yy, xx = np.mgrid[0:H, 0:W]
        r = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .62)) ** 2)
        s.vig = np.clip(1.15 - r ** 2 * .75, .25, 1).astype(np.float32)
        pal = ep.get("palette") or {}
        s.tone = np.array(hexc(pal.get("tone", "#E8D9B5")), np.float32) / 255
        s.accent = hexc(pal.get("accent", "#C8102E"))

    def prep_photo(s, key):
        im = s.imgs[key]["im"].convert("L")
        im = ImageOps.autocontrast(im, cutoff=1)
        a = np.asarray(im).astype(np.float32) / 255
        rgb = a[..., None] * s.tone[None, None, :] * 1.05 + (1 - a[..., None]) * np.array([.08, .06, .05], np.float32) * a[..., None]
        return np.clip(rgb, 0, 1)

    def scene(s, L, idx, total):
        ep = s.ep; kind = L["kind"]
        key = L.get("img") or (s.keys[idx % len(s.keys)] if s.keys else None)
        photo = s.prep_photo(key) if key else np.ones((1200, 900, 3), np.float32) * s.tone
        ph, pw = photo.shape[:2]
        # 背景層：放大模糊；前景層：照片本身（羽化邊）
        sc_bg = max(W / pw, H / ph) * 1.25
        bg = cv2.resize(photo, (int(pw * sc_bg), int(ph * sc_bg)))
        bg = cv2.GaussianBlur(bg, (0, 0), 18) * .55
        sc_fg = min((W - 120) / pw, 1180 / ph)
        fg = cv2.resize(photo, (int(pw * sc_fg), int(ph * sc_fg)), interpolation=cv2.INTER_AREA)
        fh, fw = fg.shape[:2]
        mask = np.zeros((fh, fw), np.float32); mask[18:-18, 18:-18] = 1
        mask = cv2.GaussianBlur(mask, (0, 0), 9)
        credit = s.imgs[key].get("credit", "") if key else ""
        # 文字層（RGBA）
        txt = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(txt)
        cjk = ep.get("lang", "zh") == "zh"
        if kind == "hook":
            f, tls = fit_lines(ep["title"], "serif" if cjk else "anton", 120, W - 160, 2)
            y = 210
            for ln in tls:
                d.text((W // 2 + 4, y + 4), ln, font=f, fill=(0, 0, 0, 160), anchor="mt")
                d.text((W // 2, y), ln, font=f, fill=(245, 236, 214, 255), anchor="mt"); y += f.size + 20
            d.line([(W // 2 - 160, y + 20), (W // 2 + 160, y + 20)], fill=s.accent + (255,), width=6)
        else:
            big = L["big"]
            if re.fullmatch(r"\d{4}", big):
                draw_text(d, (90, 230), big, F("bebas", 230), (245, 236, 214, 235), "lt", spacing=8)
            else:
                fb, bls = fit_lines(big, "serif" if is_cjk(big) else "anton", 104, W - 180, 2)
                y = 240
                for ln in bls:
                    d.text((92, y + 3), ln, font=fb, fill=(0, 0, 0, 150), anchor="lt")
                    d.text((90, y), ln, font=fb, fill=(245, 236, 214, 255), anchor="lt"); y += fb.size + 14
            d.rectangle([90, 200, 110, 216], fill=s.accent + (255,))
        if credit:
            draw_text(d, (W - 80, 1540 - 20), credit[:60], F("reg", 24), (230, 220, 200, 200), "rb")
        # 紀錄片字幕條
        main, sub = caption_lines(L, ep)
        fm = F("bold", 50) if is_cjk(main) else F("bold", 50)
        mls = wrap(main, fm, W - 220)[:3]
        fsb = F("reg", 32); sls = wrap(sub, fsb, W - 240)[:2] if sub else []
        hh = len(mls) * (fm.size + 12) + len(sls) * (fsb.size + 8) + 56
        y0 = H - 130 - hh
        d.rectangle([60, y0, W - 60, H - 130], fill=(12, 10, 8, 200))
        d.rectangle([60, y0, 72, H - 130], fill=s.accent + (255,))
        y = y0 + 28
        for ln in mls: d.text((110, y), ln, font=fm, fill=(245, 236, 214, 255), anchor="lt"); y += fm.size + 12
        for ln in sls: d.text((110, y + 4), ln, font=fsb, fill=(200, 188, 160, 255), anchor="lt"); y += fsb.size + 8
        txt = np.asarray(txt).astype(np.float32) / 255
        ta = txt[..., 3:4]; trgb = txt[..., :3]
        rng = random.Random(idx)
        dirx = rng.choice([-1, 1])

        def frame(lt, dur, t):
            p = lt / max(dur, .5)
            # 背景慢推、前景反向平移＝視差
            bh, bw = bg.shape[:2]
            bx = int((bw - W) / 2 + dirx * 40 * p); by = int((bh - H) / 2 - 30 * p)
            img = bg[max(0, by):max(0, by) + H, max(0, bx):max(0, bx) + W].copy()
            if img.shape[0] < H or img.shape[1] < W: img = cv2.resize(img, (W, H))
            z = 1.0 + .07 * p
            fgz = cv2.resize(fg, None, fx=z, fy=z) if z > 1.002 else fg
            mz = cv2.resize(mask, (fgz.shape[1], fgz.shape[0]))
            fx_ = int((W - fgz.shape[1]) / 2 - dirx * 55 * p); fy_ = int(480 + 600 - fgz.shape[0] / 2 + 20 * p)
            x0, y0_ = max(0, fx_), max(0, fy_); x1, y1 = min(W, fx_ + fgz.shape[1]), min(H, fy_ + fgz.shape[0])
            sub_ = fgz[y0_ - fy_:y1 - fy_, x0 - fx_:x1 - fx_]; ms_ = mz[y0_ - fy_:y1 - fy_, x0 - fx_:x1 - fx_, None]
            img[y0_:y1, x0:x1] = img[y0_:y1, x0:x1] * (1 - ms_) + sub_ * ms_
            # 開場淡入（由暗轉亮，像投影機）
            fade = ease(lt / .5)
            img *= (0.15 + .85 * fade)
            # 膠片閃爍＋顆粒＋暗角
            fl = 1 + .035 * math.sin(t * 23) * math.sin(t * 7.3)
            img = img * s.vig[..., None] * fl + s.grain[int(t * 24) % 4][..., None] * .045
            # 灰塵刮痕
            r2 = random.Random(int(t * 24))
            for _ in range(2):
                if r2.random() < .5:
                    x = r2.randint(0, W - 1); img[:, x:x + 2] *= .7
            # 文字：淡入
            a = ease((lt - .15) / .45)
            img = img * (1 - ta * a) + trgb * ta * a
            return (np.clip(img, 0, 1) * 255).astype(np.uint8)
        return frame


# ================================================================ S2 拼貼雜誌風
class S2:
    """紙張底＋半色調剪報照片＋勒索信大標＋紙膠帶；12fps 逐格抖動，刻意手作。"""
    def __init__(s, ep, imgs):
        s.ep = ep; s.imgs = imgs; s.keys = list(imgs.keys())
        rng = np.random.default_rng(9)
        n = rng.random((H // 3, W // 3)).astype(np.float32)
        n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.5), (W, H))
        fib = rng.random((H, W)).astype(np.float32); fib = cv2.GaussianBlur(fib, (0, 0), .6)
        paper = np.array(hexc((ep.get("palette") or {}).get("paper", "#EDE3CF")), np.float32) / 255
        s.paper = Image.fromarray((np.clip(paper[None, None] * (0.92 + .08 * n[..., None]) * (0.97 + .03 * fib[..., None]), 0, 1) * 255).astype(np.uint8))
        pal = ep.get("palette") or {}
        s.scraps = [hexc(c) for c in pal.get("scraps", ["#E63946", "#1D3557", "#F1C453", "#FFFFFF", "#2B2B2B", "#A8DADC"])]

    def halftone(s, im, size, tint):
        g = ImageOps.autocontrast(im.convert("L"), cutoff=2)
        g = ImageOps.fit(g, size, Image.LANCZOS)
        a = np.asarray(g).astype(np.float32) / 255
        step = 9
        small = cv2.resize(a, (size[0] // step, size[1] // step), interpolation=cv2.INTER_AREA)
        out = Image.new("RGB", size, (245, 240, 228)); d = ImageDraw.Draw(out)
        for j in range(small.shape[0]):
            for i in range(small.shape[1]):
                r = (1 - small[j, i]) * step * .72
                if r > .6:
                    cx, cy = i * step + step / 2 + (j % 2) * step / 2, j * step + step / 2
                    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=tint)
        return out

    def torn(s, im, seed):
        rng = random.Random(seed); w, h = im.size
        m = Image.new("L", (w, h), 0); d = ImageDraw.Draw(m)
        pts = []
        for x in range(0, w + 1, 18): pts.append((x, rng.randint(0, 14)))
        for y in range(0, h + 1, 18): pts.append((w - rng.randint(0, 14), y))
        for x in range(w, -1, -18): pts.append((x, h - rng.randint(0, 14)))
        for y in range(h, -1, -18): pts.append((rng.randint(0, 14), y))
        d.polygon(pts, fill=255)
        im = im.convert("RGBA"); im.putalpha(m); return im

    def ransom(s, text, size, seed, maxw):
        rng = random.Random(seed)
        pieces = []
        cjk = is_cjk(text)
        for ch in text:
            if ch.strip() == "":
                pieces.append(None); continue
            bg = rng.choice(s.scraps); fg = (255, 255, 255) if sum(bg) < 400 else (25, 25, 25)
            kind = rng.choice(["black", "serif", "bold"]) if cjk else rng.choice(["anton", "deco", "bebas", "type"])
            f = F(kind, int(size * rng.uniform(.85, 1.1)))
            tw, th, bb = text_size(ch, f)
            pw, ph = int(tw + size * .35), int(size * 1.25)
            p = Image.new("RGBA", (pw, ph), bg + (255,)); d = ImageDraw.Draw(p)
            d.text((pw / 2, ph / 2), ch, font=f, fill=fg, anchor="mm")
            p = s.torn(p.convert("RGB"), rng.randint(0, 9999)).rotate(rng.uniform(-8, 8), expand=True, resample=Image.BICUBIC)
            pieces.append(p)
        # 排版：自動換行
        rows, cur, cw = [], [], 0
        for p in pieces:
            pw = p.width if p else size // 2
            if cw + pw > maxw and cur: rows.append(cur); cur, cw = [], 0
            cur.append(p); cw += pw - 6
        if cur: rows.append(cur)
        return rows

    def scene(s, L, idx, total):
        ep = s.ep; kind = L["kind"]; rng = random.Random(idx * 31)
        cjk = ep.get("lang", "zh") == "zh"
        layers = []   # (RGBA 圖, x, y, 出現時間)
        key = L.get("img") or (s.keys[idx % len(s.keys)] if s.keys else None)
        if key:
            tint = rng.choice([s.scraps[1], (30, 30, 30), s.scraps[0]])
            ph = s.halftone(s.imgs[key]["im"], (820, 760), tint)
            ph = s.torn(ph, idx).rotate(rng.uniform(-5, 5), expand=True, resample=Image.BICUBIC)
            layers.append((ph, (W - ph.width) // 2 + rng.randint(-40, 40), 640, .05))
            # 紙膠帶
            for k in range(2):
                tp = Image.new("RGBA", (220, 64), (240, 220, 140, 190))
                tp = tp.rotate(rng.choice([-1, 1]) * rng.uniform(25, 40), expand=True, resample=Image.BICUBIC)
                layers.append((tp, (W - ph.width) // 2 + (k * (ph.width - 180)) - 20, 610 + k * 10, .2))
            cr = s.imgs[key].get("credit", "")
        else:
            cr = ""
        # 大標
        head = ep["title"] if kind == "hook" else (ep.get("question", ep["title"]) if kind in ("quiz", "answer") else L["big"])
        size = 118 if len(head) <= 8 else (96 if len(head) <= 12 else 80)
        if not cjk: size = int(size * .9)
        rows = s.ransom(head, size, idx, W - 160)
        y = 220
        for r_ in rows[:3]:
            rw = sum((p.width if p else size // 2) - 6 for p in r_)
            x = (W - rw) // 2
            for k, p in enumerate(r_):
                if p:
                    layers.append((p, x, y + rng.randint(-8, 8), .02 + k * .045))
                    x += p.width - 6
                else:
                    x += size // 2
            y += int(size * 1.3)
        # 選項或小字：撕下來的紙條
        extra = []
        if kind in ("quiz", "answer"):
            opts = ep.get("opts") or L.get("opts") or []
            ans = L.get("ans") if kind == "answer" else None
            for k, o in enumerate(opts[:3]):
                strip = Image.new("RGB", (W - 260, 130), (255, 255, 255) if ans != "ABC"[k] else s.scraps[2])
                d = ImageDraw.Draw(strip)
                draw_text(d, (40, 65), "ABC"[k] + ". " + o, fit_font("ABC"[k] + ". " + o, "black" if is_cjk(o) else "anton", 66, W - 340), (25, 25, 25), "lm")
                strip = s.torn(strip, 77 + k).rotate(rng.uniform(-3, 3), expand=True, resample=Image.BICUBIC)
                yy = (y + 30 if not key else 1440 - 3 * 150) + k * 150
                if key: yy = 640 + k * 150 + 830 - 450 - 40
                extra.append((strip, 130, yy, .5 + k * .2))
            if ans:
                st = Image.new("RGBA", (360, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(st)
                d.ellipse([5, 5, 355, 155], outline=s.scraps[0] + (255,), width=12)
                draw_text(d, (180, 80), ("答案 " if cjk else "") + ans, F("black", 80), s.scraps[0] + (255,), "mm")
                st = st.rotate(-12, expand=True)
                extra.append((st, W - 420, (extra[0][2] if extra else 900) - 120, .6))
        elif kind == "item" and L.get("small"):
            sm = L["small"]; fs = F("bold", 52) if is_cjk(sm) else F("type", 50)
            ls = wrap(sm, fs, W - 300)[:2]
            strip = Image.new("RGB", (W - 220, 60 + 72 * len(ls)), (255, 255, 255)); d = ImageDraw.Draw(strip)
            for k, ln in enumerate(ls): d.text((40, 35 + k * 72), ln, font=fs, fill=(25, 25, 25))
            strip = s.torn(strip, idx + 5).rotate(rng.uniform(-2.5, 2.5), expand=True, resample=Image.BICUBIC)
            extra.append((strip, 110, 1430 - strip.height if key else y + 60, .45))
        if L.get("n"):
            nb = Image.new("RGBA", (190, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(nb)
            d.ellipse([0, 0, 190, 190], fill=s.scraps[0] + (255,)); draw_text(d, (95, 98), str(L["n"]), F("anton", 120), (255, 255, 255, 255), "mm")
            extra.append((nb.rotate(rng.uniform(-10, 10), resample=Image.BICUBIC), 70, 560, .3))
        layers += extra
        # 字幕紙條（固定）
        main, sub = caption_lines(L, ep)
        fm = F("bold", 48); mls = wrap(main, fm, W - 240)[:3]
        fsb = F("reg", 30); sls = wrap(sub, fsb, W - 260)[:2] if sub else []
        hh = len(mls) * (fm.size + 10) + len(sls) * (fsb.size + 8) + 50
        cap = Image.new("RGB", (W - 140, hh), (25, 25, 25)); d = ImageDraw.Draw(cap)
        yy = 26
        for ln in mls: d.text(((W - 140) // 2, yy), ln, font=fm, fill=(250, 245, 230), anchor="mt"); yy += fm.size + 10
        for ln in sls: d.text(((W - 140) // 2, yy + 4), ln, font=fsb, fill=s.scraps[2], anchor="mt"); yy += fsb.size + 8
        cap = s.torn(cap, idx + 99)
        base_ = s.paper.copy()
        if cr: draw_text(ImageDraw.Draw(base_), (W - 70, H - 150 - hh - 16), cr[:60], F("reg", 22), (90, 80, 70), "rb")
        base_.paste(cap, (70, H - 130 - hh), cap)

        def frame(lt, dur, t):
            q = int(t * 12)          # 12fps 逐格
            r3 = random.Random(q * 7 + idx)
            img = base_.copy()
            for (im, x, y, at) in layers:
                if lt < at: continue
                pop = ease((lt - at) / .12)
                jx, jy = r3.randint(-2, 2), r3.randint(-2, 2)
                if pop < 1:
                    sc = .7 + .3 * pop
                    im2 = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))))
                    img.paste(im2, (int(x + (im.width - im2.width) / 2) + jx, int(y + (im.height - im2.height) / 2) + jy), im2)
                else:
                    img.paste(im, (x + jx, y + jy), im)
            return np.asarray(img)
        return frame


STYLES = {"S7": S7, "S5": S5, "S3": S3, "S2": S2}


# ---------------------------------------------------------------- 聲音
def make_audio(ep, voice, scenes, dur, work):
    import jzaudio as A
    SR = A.SR
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(voice), "-ar", str(SR), "-ac", "1", str(work / "v.wav")], check=True)
    import soundfile as sf
    v, _ = sf.read(str(work / "v.wav"))
    n = int(dur * SR); vv = np.zeros(n); i0 = int(LEAD * SR); vv[i0:i0 + len(v)] = v[:max(0, n - i0)]
    style = ep["style"]
    mus = A.Track(dur + .5)
    mk = (ep.get("music") or {}).get("kind") or {"S7": "swing", "S5": "five", "S3": "ballad", "S2": "gypsy"}[style]
    if mk == "swing":
        A.swing_band(mus, dur + .5, (ep.get("music") or {}).get("bpm", 144), ['Fmaj7', 'D7', 'Gm7', 'C7'], {'horns': 1, 'lead': 1, 'ptop': 68})
    elif mk == "bossa":
        A.swing_band(mus, dur + .5, 132, ['Cmaj7', 'Am7', 'Dm7', 'G7'], {'two': 1, 'brush': 1, 'swing': .5, 'ptop': 66})
    else:
        getattr(A, mk)(mus, dur + .5, {})
    M = A.reverb(mus.st(), 1.6, .2)[:n]
    fo = int(SR * 1.4); M[-fo:] *= np.linspace(1, 0, fo)[:, None]
    fx = A.Track(dur + 2)
    def press():
        k = int(SR * .35); tt = np.arange(k) / SR
        return A.lp(A.noise(k), 600) * np.exp(-tt * 18) * .9 + np.sin(2 * np.pi * 70 * tt) * np.exp(-tt * 14) * .6
    for j, sc in enumerate(scenes):
        st = sc["start"]; kd = sc["kind"]
        if style == "S7":
            fx.add(A.sfx('paper'), max(0, st - .05), -.2, .6); fx.add(press(), st + .05, 0, .85); fx.add(press(), st + .35, .1, .65)
        elif style == "S5":
            fx.add(A.sfx('whoosh'), max(0, st - .1), .3, .5); fx.add(A.sfx('pop'), st + .35, 0, .5)
            for k in range(3): fx.add(A.sfx('tick'), st + .5 + k * .12, -.2, .4)
        elif style == "S3":
            if j == 0: fx.add(A.sfx('projector'), 0, 0, .5)
            fx.add(A.sfx('page'), max(0, st - .05), 0, .45); fx.add(A.sfx('whoosh'), max(0, st - .2), -.3, .25)
        elif style == "S2":
            fx.add(A.sfx('paper'), max(0, st - .05), -.3, .7)
            for k in range(4): fx.add(A.sfx('tap'), st + .05 + k * .07, .2 * (k % 2), .35)
        if kd == "answer": fx.add(A.sfx('ding'), st + .45, 0, .7); fx.add(A.sfx('stamp'), st + .6, .1, .6)
        if kd == "quiz":
            for k in range(3): fx.add(A.sfx('pop'), st + k * .25 + .1, -.3 + k * .3, .45)
        if kd == "outro": fx.add(A.sfx('chord'), st + .2, 0, .5)
    Fx = A.reverb(fx.st(), .9, .1)[:n]
    V = np.stack([vv, vv], 1)
    rms = lambda x: np.sqrt(np.mean(x ** 2)) + 1e-9
    V = V / rms(V[V != 0] if np.any(V) else V) * 10 ** (-19 / 20)
    M = M / rms(M) * 10 ** (-31 / 20)
    e = np.abs(vv); k = int(.1 * SR); e = np.convolve(e, np.ones(k) / k, 'same')
    duck = 1 - .4 * np.clip(e / (e.max() * .25 + 1e-9), 0, 1)
    M = M * duck[:, None]
    Fx = Fx / (np.abs(Fx).max() + 1e-9) * .3
    out = {}
    for name, x in [("A", V + M + Fx * .7), ("B", V + Fx)]:
        p = work / f"mix{name}.wav"; sf.write(str(p), np.clip(x, -1, 1) * .8, SR); out[name] = p
    return out


# ---------------------------------------------------------------- 主流程
def build(ep, ep_dir, work, no_align):
    lines = ep["lines"]
    lang = ep.get("lang", "zh")
    for l in lines: l["say"] = l.get("say") or (l["zh"] if lang == "zh" else l["en"])
    if ep.get("audio"):
        voice = (ep_dir / ep["audio"]).resolve()
    else:
        voice = base.make_voice({"lines": [{"zh": l["say"]} for l in lines], "tts": ep.get("tts", {"engine": "elevenlabs"})}, ep_dir, work)
    vd = base.probe_duration(voice)
    spans = align(lines, voice, vd, lang, no_align)
    dur = vd + LEAD + TAIL
    n = len(lines); cnt = 0
    P = []
    for i, l in enumerate(lines):
        L = parse_line(l, i, n, ep)
        if L["kind"] == "item" and ep.get("numbered"):
            cnt += 1; L["n"] = cnt
        P.append(L)
    if any(L["kind"] == "quiz" for L in P):
        qi = next(L for L in P if L["kind"] == "quiz")
        ep.setdefault("opts", qi.get("opts"))
    scenes = []
    for i, (L, (a, b)) in enumerate(zip(P, spans)):
        st = 0 if i == 0 else a + LEAD
        en = (spans[i + 1][0] + LEAD) if i + 1 < n else dur
        scenes.append({"start": st, "end": en, "kind": L["kind"], "L": L})
    return voice, dur, scenes


def load_images(ep, ep_dir, work):
    out = {}
    for k, spec in (ep.get("images") or {}).items():
        try:
            im = base.fetch_image(spec, ep_dir, work)
            im.thumbnail((1800, 1800)); out[k] = {"im": im, "credit": spec.get("credit", "")}
        except SystemExit as e:
            print("圖片略過：", k, e, flush=True)
    return out


def render_video(ep, scenes, dur, imgs, out_mp4, preview=None, prevdir=None):
    st = STYLES[ep["style"]](ep, imgs)
    total = len(scenes)
    funcs = [st.scene(sc["L"], i, total) for i, sc in enumerate(scenes)]
    def at(t):
        j = max(i for i, sc in enumerate(scenes) if sc["start"] <= t + 1e-6)
        sc = scenes[j]
        return funcs[j](t - sc["start"], sc["end"] - sc["start"], t)
    if preview:
        prevdir.mkdir(parents=True, exist_ok=True)
        for t in preview:
            Image.fromarray(at(t)).save(prevdir / f"prev_{ep['id']}_{t:05.1f}.jpg", quality=86)
        return
    fps = 12 if ep["style"] == "S2" else FPS
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(fps), "-i", "-", "-vf", f"fps={FPS}", "-c:v", "libx264", "-preset", "veryfast",
                           "-crf", "17", "-pix_fmt", "yuv420p", str(out_mp4)], stdin=subprocess.PIPE)
    N = int(dur * fps)
    for i in range(N):
        ff.stdin.write(np.ascontiguousarray(at(i / fps)).tobytes())
        if i % 120 == 0: print(f"畫面 {i}/{N}", flush=True)
    ff.stdin.close(); ff.wait()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode"); ap.add_argument("--outdir", required=True)
    ap.add_argument("--workdir", default="/tmp/reel-styles"); ap.add_argument("--no-align", action="store_true")
    ap.add_argument("--preview")
    a = ap.parse_args()
    ep_path = Path(a.episode).resolve(); ep = json.loads(ep_path.read_text(encoding="utf-8"))
    work = Path(a.workdir); work.mkdir(parents=True, exist_ok=True)
    out = Path(a.outdir).resolve(); out.mkdir(parents=True, exist_ok=True)
    voice, dur, scenes = build(ep, ep_path.parent, work, a.no_align)
    print("場景：", [(round(s["start"], 2), s["kind"], s["L"]["big"]) for s in scenes], flush=True)
    imgs = load_images(ep, ep_path.parent, work)
    if a.preview:
        render_video(ep, scenes, dur, imgs, None, [float(x) for x in a.preview.split(",")], out); return
    vid = work / "video.mp4"
    render_video(ep, scenes, dur, imgs, vid)
    mixes = make_audio(ep, voice, scenes, dur, work)
    name = ep["id"]
    for k, label in [("A", "配音配樂版"), ("B", "人聲音效版")]:
        o = out / f"{name}_{label}.mp4"
        base.sh(["ffmpeg", "-y", "-loglevel", "error", "-i", str(vid), "-i", str(mixes[k]),
                 "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-map", "0:v", "-map", "1:a",
                 "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "5M", "-bufsize", "10M",
                 "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(o)])
        base.check(o)


if __name__ == "__main__":
    main()
