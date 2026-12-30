"""S1 紙卡故事動畫場景零件庫。

所有場景零件遵守統一介面：
    fn(lt: float, params: dict, ctx: dict) -> PIL.Image (RGBA, 1080x1920)

安全區規範（1080x1920）：
- 頂部 230px（y < 230）僅放頂欄 chrome 與照片授權標註，不放主視覺元素
- 底部 480px（y > 1440）不放主視覺元素；雙語字幕固定在 y ≈ 1405
- 右側 230px（x > 850）不放重要文字或按鈕膠囊
"""
from __future__ import annotations

import math
import os
import random
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
SAFE_TOP = 230
SAFE_BOTTOM = H - 480  # 1440
SAFE_RIGHT = W - 230   # 850

DEFAULT_PALETTE: dict[str, tuple[int, int, int]] = {
    "OR": (255, 122, 26),
    "NV": (20, 33, 61),
    "TL": (15, 139, 141),
    "CO": (232, 71, 47),
    "IK": (22, 22, 26),
    "PU": (91, 42, 134),
    "PA": (251, 246, 238),
    "WH": (255, 255, 255),
    "GD": (255, 200, 90),
}

# 字型候選清單（依序支援 Ubuntu/GitHub Actions 與 macOS 本機）
FONT_CANDIDATES = {
    "sans": [
        ("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 3),
        ("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 0),
        ("/usr/share/fonts/noto-cjk/NotoSansCJK-Bold.ttc", 3),
        ("/System/Library/Fonts/STHeiti Medium.ttc", 0),
        ("/System/Library/Fonts/Hiragino Sans GB.ttc", 2),
        ("/System/Library/Fonts/Supplemental/Arial Unicode.ttf", 0),
    ],
    "black": [
        ("/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc", 3),
        ("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 3),
        ("/usr/share/fonts/noto-cjk/NotoSansCJK-Black.ttc", 3),
        ("/System/Library/Fonts/STHeiti Medium.ttc", 0),
        ("/System/Library/Fonts/Hiragino Sans GB.ttc", 2),
        ("/System/Library/Fonts/Supplemental/Arial Unicode.ttf", 0),
    ],
    "serif": [
        ("/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc", 3),
        ("/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc", 3),
        ("/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc", 3),
        ("/System/Library/Fonts/Supplemental/Songti.ttc", 2),
        ("/System/Library/Fonts/STHeiti Medium.ttc", 0),
        ("/System/Library/Fonts/Supplemental/Arial Unicode.ttf", 0),
    ],
    "italic": [
        ("/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf", 0),
        ("/usr/share/fonts/truetype/lora/Lora-Italic.ttf", 0),
        ("/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf", 0),
        ("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf", 0),
        ("/System/Library/Fonts/Supplemental/Georgia Italic.ttf", 0),
        ("/System/Library/Fonts/Supplemental/Baskerville.ttc", 1),
        ("/System/Library/Fonts/Supplemental/Arial Italic.ttf", 0),
    ],
}

_FONT_PATH_CACHE: dict[str, tuple[str, int]] = {}
_FONT_CACHE: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}
_TEXT_CACHE: dict[tuple, Image.Image] = {}
_CARD_CACHE: dict[tuple, Image.Image] = {}
_PHOTO_CACHE: dict[tuple, Image.Image] = {}


def _resolve_font(role: str) -> tuple[str, int]:
    if role not in _FONT_PATH_CACHE:
        for path, idx in FONT_CANDIDATES[role]:
            if os.path.exists(path):
                _FONT_PATH_CACHE[role] = (path, idx)
                break
        else:
            raise FileNotFoundError(
                f"找不到字型 role={role}，已檢查：{[p for p, _ in FONT_CANDIDATES[role]]}"
            )
    return _FONT_PATH_CACHE[role]


def get_font(role: str, size: int) -> ImageFont.FreeTypeFont:
    key = (role, size)
    if key not in _FONT_CACHE:
        path, idx = _resolve_font(role)
        try:
            _FONT_CACHE[key] = (
                ImageFont.truetype(path, size, index=idx)
                if path.endswith(".ttc")
                else ImageFont.truetype(path, size)
            )
        except Exception:
            _FONT_CACHE[key] = ImageFont.truetype(path, size)
    return _FONT_CACHE[key]


def parse_color(val: Any, palette: dict[str, tuple[int, int, int]]) -> tuple[int, int, int]:
    if isinstance(val, (list, tuple)) and len(val) >= 3:
        return (int(val[0]), int(val[1]), int(val[2]))
    if isinstance(val, str):
        if val in palette:
            return palette[val]
        if val in DEFAULT_PALETTE:
            return DEFAULT_PALETTE[val]
        s = val.lstrip("#")
        if len(s) == 6:
            return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))
    return DEFAULT_PALETTE["OR"]


def is_light_color(col: tuple[int, int, int]) -> bool:
    r, g, b = col
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    return lum > 145


# ---------- Easing & Math ----------
def cl(x: float, a: float = 0.0, b: float = 1.0) -> float:
    return max(a, min(b, x))


def pr(t: float, a: float, b: float) -> float:
    return cl((t - a) / (b - a)) if b > a else float(t >= a)


def eo(x: float) -> float:
    return 1.0 - (1.0 - x) ** 3


def eio(x: float) -> float:
    return 4.0 * x**3 if x < 0.5 else 1.0 - (-2.0 * x + 2.0) ** 3 / 2.0


def back(x: float, s: float = 1.7) -> float:
    x = x - 1.0
    return x * x * ((s + 1.0) * x + s) + 1.0


def lerp(a: float, b: float, x: float) -> float:
    return a + (b - a) * x


# ---------- Drawing Primitives ----------
def solid(c: tuple[int, int, int]) -> Image.Image:
    return Image.new("RGBA", (W, H), c + (255,))


def text_layer(
    txt: str,
    role: str,
    size: int,
    fill: tuple[int, int, int],
    stroke: int = 0,
    sf: tuple[int, int, int] = (0, 0, 0),
) -> Image.Image:
    key = (txt, role, size, fill, stroke, sf)
    if key not in _TEXT_CACHE:
        f = get_font(role, size)
        b = f.getbbox(txt, stroke_width=stroke)
        w = max(1, b[2] - b[0] + 24)
        h = max(1, b[3] - b[1] + 24)
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(im).text(
            (12 - b[0], 12 - b[1]),
            txt,
            font=f,
            fill=fill,
            stroke_width=stroke,
            stroke_fill=sf,
        )
        _TEXT_CACHE[key] = im
    return _TEXT_CACHE[key]


def place(
    base: Image.Image,
    im: Image.Image,
    cx: float,
    cy: float,
    sc: float = 1.0,
    rot: float = 0.0,
    al: float = 1.0,
) -> None:
    if sc <= 0.01 or al <= 0.01:
        return
    if abs(sc - 1.0) > 1e-3:
        im = im.resize(
            (max(1, int(im.width * sc)), max(1, int(im.height * sc))),
            Image.BILINEAR,
        )
    if abs(rot) > 0.05:
        im = im.rotate(rot, Image.BILINEAR, expand=True)
    if al < 0.999:
        a = im.getchannel("A").point(lambda v: int(v * al))
        im = im.copy()
        im.putalpha(a)
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def reveal(base: Image.Image, im: Image.Image, cx: float, cy: float, p: float) -> None:
    if p <= 0:
        return
    w = int(im.width * p)
    if w <= 0:
        return
    part = im.crop((0, 0, w, im.height))
    if p < 1.0:
        a = np.array(part.getchannel("A"), dtype=np.float32)
        fe = min(50, w)
        a[:, w - fe :] *= np.linspace(1.0, 0.0, fe)[None, :]
        part.putalpha(Image.fromarray(a.astype(np.uint8)))
    base.alpha_composite(part, (int(cx - im.width // 2), int(cy - im.height // 2)))


def disc(
    base: Image.Image,
    cx: float,
    cy: float,
    r: float,
    col: tuple[int, int, int],
    a: int = 255,
) -> None:
    if r <= 0:
        return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (a,))
    base.alpha_composite(lay)


def paper_card(
    w: int, h: int, col: tuple[int, int, int] = DEFAULT_PALETTE["PA"], rad: int = 26
) -> Image.Image:
    key = (w, h, col, rad)
    if key not in _CARD_CACHE:
        c = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(c).rounded_rectangle((0, 0, w - 1, h - 1), rad, fill=col + (255,))
        sh = Image.new("RGBA", (w + 120, h + 120), (0, 0, 0, 0))
        m = Image.new("L", (w, h), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), rad, fill=120)
        sh.paste((0, 0, 0, 255), (60, 76), m)
        sh = sh.filter(ImageFilter.GaussianBlur(20))
        sh.alpha_composite(c, (60, 60))
        _CARD_CACHE[key] = sh
    return _CARD_CACHE[key]


def vinyl(
    base: Image.Image,
    cx: float,
    cy: float,
    r: float,
    col: tuple[int, int, int],
    lab: tuple[int, int, int] | None = None,
) -> None:
    if r <= 2:
        return
    disc(base, cx, cy, r, col)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for k in range(1, 9):
        rr = r * (0.3 + 0.085 * k)
        if rr < r:
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(255, 255, 255, 28), width=2)
    base.alpha_composite(lay)
    if lab:
        disc(base, cx, cy, int(r * 0.28), lab)
    disc(base, cx, cy, int(r * 0.04), (0, 0, 0))


def stamp_badge(
    base: Image.Image,
    cx: float,
    cy: float,
    txt: str,
    p: float,
    col: tuple[int, int, int] = DEFAULT_PALETTE["CO"],
    size: int = 210,
) -> None:
    if p <= 0:
        return
    s = lerp(2.4, 1.0, eo(p))
    f = get_font("black", int(size * 0.5))
    b = f.getbbox(txt)
    w = b[2] - b[0] + 80
    h = b[3] - b[1] + 60
    box = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(box)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=col + (240,))
    d.text((w / 2, h / 2), txt, font=f, fill=DEFAULT_PALETTE["WH"], anchor="mm")
    place(base, box, cx, cy, s, -7, min(1.0, p * 3.0))


def load_photo_card(
    photo_path: Path,
    target_h: int,
    max_w: int = 720,
    margin: int = 18,
    paper_col: tuple[int, int, int] = DEFAULT_PALETTE["PA"],
) -> Image.Image:
    key = (str(photo_path), target_h, max_w, margin, paper_col)
    if key not in _PHOTO_CACHE:
        im = Image.open(photo_path).convert("RGB")
        w = int(im.width * target_h / im.height)
        h = target_h
        if w > max_w:
            h = int(h * max_w / w)
            w = max_w
        im = im.resize((w, h), Image.LANCZOS)
        c = Image.new("RGBA", (w + 2 * margin, h + 2 * margin), paper_col + (255,))
        c.paste(im, (margin, margin))
        sh = Image.new("RGBA", (c.width + 120, c.height + 120), (0, 0, 0, 0))
        mk = Image.new("L", c.size, 130)
        sh.paste((0, 0, 0, 255), (60, 76), mk)
        sh = sh.filter(ImageFilter.GaussianBlur(22))
        sh.alpha_composite(c, (60, 60))
        _PHOTO_CACHE[key] = sh
    return _PHOTO_CACHE[key]


# ---------- Chrome & Subtitles ----------
def wrap_cjk(txt: str, f: ImageFont.FreeTypeFont, max_w: int, d: ImageDraw.ImageDraw) -> list[str]:
    """中英混排斷行：不拆英文單字、不讓標點單獨落在新行開頭。"""
    import re as _re

    tokens = _re.findall(r"[A-Za-z0-9'’.-]+|.", txt)
    no_start = set("。？！，、：；）】」』.,?!;:")
    out: list[str] = []
    cur = ""
    for tok in tokens:
        if cur and d.textlength(cur + tok, font=f) > max_w:
            if tok in no_start:
                cur += tok
                continue
            out.append(cur)
            cur = tok.lstrip() if tok == " " else tok
        else:
            cur += tok
    if cur:
        out.append(cur)
    return out


def draw_chrome(base: Image.Image, tag: str, channel: str, light: bool) -> None:
    col = (30, 26, 22, 220) if light else (255, 255, 255, 215)
    d = ImageDraw.Draw(base)
    f = get_font("sans", 28)
    d.text((56, 104), f"● {tag}", font=f, fill=col)
    d.text((W - 56 - d.textlength(channel, font=f), 104), channel, font=f, fill=col)
    d.line((56, 150, W - 56, 150), fill=col[:3] + (90,), width=2)


def draw_credit(base: Image.Image, credit_text: str, light: bool) -> None:
    if not credit_text:
        return
    col = (30, 26, 22, 200) if light else (235, 225, 205, 200)
    ImageDraw.Draw(base).text((56, 166), credit_text, font=get_font("sans", 24), fill=col)


def draw_subtitle(
    base: Image.Image,
    line: dict[str, Any],
    lt: float,
    light: bool,
    palette: dict[str, tuple[int, int, int]],
) -> None:
    zh = line["zh"]
    en = line.get("en", "")
    hl = line.get("hl", [])
    p = eo(pr(lt, 0.0, 0.35))
    if p <= 0:
        return
    f = get_font("sans", 50)
    lay = Image.new("RGBA", (W, 340), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ik = palette.get("IK", DEFAULT_PALETTE["IK"])
    wh = palette.get("WH", DEFAULT_PALETTE["WH"])
    gd = palette.get("GD", DEFAULT_PALETTE["GD"])
    main_col = ik if light else wh
    hc = (150, 30, 10) if light else gd
    st = 0 if light else 3

    mark = [False] * len(zh)
    for h_word in hl:
        k = zh.find(h_word)
        if k >= 0:
            for j in range(k, k + len(h_word)):
                mark[j] = True

    y = 0
    pos = 0
    for ln in wrap_cjk(zh, f, 920, d):
        x = (W - d.textlength(ln, font=f)) / 2
        for ch in ln:
            while pos < len(zh) and zh[pos] != ch:
                pos += 1
            c = hc if (pos < len(mark) and mark[pos]) else main_col
            d.text((x, y), ch, font=f, fill=c, stroke_width=st, stroke_fill=(0, 0, 0, 200))
            x += d.textlength(ch, font=f)
            pos += 1
        y += 68

    if en:
        fe = get_font("italic", 33)
        ec = (50, 40, 30) if light else (235, 230, 222)
        words = en.split(" ")
        cur = ""
        lines_en = []
        for w_ in words:
            n = (cur + " " + w_).strip()
            if d.textlength(n, font=fe) > 900 and cur:
                lines_en.append(cur)
                cur = w_
            else:
                cur = n
        if cur:
            lines_en.append(cur)
        for ln in lines_en:
            d.text(
                ((W - d.textlength(ln, font=fe)) / 2, y + 6),
                ln,
                font=fe,
                fill=ec,
                stroke_width=0 if light else 2,
                stroke_fill=(0, 0, 0, 150),
            )
            y += 42

    a = lay.getchannel("A").point(lambda v: int(v * p))
    lay.putalpha(a)
    base.alpha_composite(lay, (0, int(1405 + 22 * (1.0 - p))))


# ==============================================================================
# Scene Components (8 required + drum_beat for b2_05 fidelity)
# ==============================================================================

def scene_stamp_title(lt: float, params: dict[str, Any], ctx: dict[str, Any]) -> Image.Image:
    """標題大字蓋章。

    支援兩種模式：
    - mode="slam"（預設，如 b2_05 s0）：唱片彈出 + 大字砸下震動 + 下方斜體字揭曉
    - mode="stamp"（如 b2_05 s8）：唱片底 + 上方標題 + 印章蓋下震動 + 可選彩色紙屑
    """
    pal = ctx["palette"]
    bg = parse_color(params.get("bg", "OR"), pal)
    circ = parse_color(params.get("circle", "NV"), pal)
    wh = pal["WH"]
    co = parse_color(params.get("stamp_color", "CO"), pal)
    b = solid(bg)
    cx = int(params.get("cx", 480))
    mode = params.get("mode", "slam")

    if mode == "stamp":
        vinyl(b, cx, 790, 380, circ, bg)
        top_title = params.get("title", "")
        if top_title:
            top_size = int(params.get("title_size", 104))
            place(b, text_layer(top_title, "black", top_size, wh), cx, 490, 1.0, 0.0, eo(pr(lt, 0.0, 0.3)))
        st = pr(lt, 0.35, 0.7)
        sh = math.sin(lt * 80) * 16 * max(0.0, 1.0 - pr(lt, 0.7, 1.1)) if lt > 0.7 else 0.0
        stamp_badge(b, cx + sh, 810, params.get("stamp", "勝"), st, co, int(params.get("stamp_size", 280)))
        if params.get("confetti", True):
            r = random.Random(int(params.get("seed", 6)))
            cols = [pal["CO"], pal["TL"], pal["GD"], pal["WH"]]
            p = pr(lt, 0.7, 2.0)
            if p > 0:
                d = ImageDraw.Draw(b)
                for k in range(60):
                    x = 60 + r.random() * (SAFE_RIGHT - 90)
                    y = SAFE_TOP + (r.random() * 600 + 600 * p)
                    if y < SAFE_BOTTOM - 60:
                        d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=cols[k % 4])
    else:
        p = back(pr(lt, 0.0, 0.55))
        vinyl(b, cx, 740, int(370 * p), circ, bg)
        sh = math.sin(lt * 70) * 14 * max(0.0, 1.0 - pr(lt, 0.7, 1.0)) if lt > 0.7 else 0.0
        st = eo(pr(lt, 0.55, 0.85))
        title = params.get("title", "")
        title_size = int(params.get("title_size", 240 if len(title) <= 2 else 175))
        if st > 0 and title:
            place(
                b,
                text_layer(title, "black", title_size, wh, 0),
                cx + sh,
                740,
                lerp(2.0, 1.0, st),
                0.0,
                min(1.0, st * 2.0),
            )
        sub = params.get("sub", "")
        if sub:
            sub_col = parse_color(params.get("sub_color", "NV" if is_light_color(bg) else "GD"), pal)
            reveal(b, text_layer(sub, "italic", int(params.get("sub_size", 64)), sub_col), cx, 1230, eio(pr(lt, 1.0, 2.1)))
    return b


def scene_photo_card(lt: float, params: dict[str, Any], ctx: dict[str, Any]) -> Image.Image:
    """紙卡照片掉入（支援左側滑入或上方掉入，下方可配大標＋斜體副標，或數字計數器）。"""
    pal = ctx["palette"]
    bg = parse_color(params.get("bg", "TL"), pal)
    circ = parse_color(params.get("circle", "NV"), pal)
    wh = pal["WH"]
    gd = pal["GD"]
    b = solid(bg)
    cx = int(params.get("cx", 480))
    vinyl(b, cx, 760, 380, circ, bg)

    photo_key = params["photo"]
    photo_info = ctx["photos"][photo_key]
    photo_path = ctx["photos_dir"] / photo_info["file"]
    card_h = int(params.get("card_height", 560))
    card = load_photo_card(photo_path, card_h, max_w=640, paper_col=pal["PA"])
    angle = float(params.get("angle", -5))
    enter = params.get("enter", "left")
    cy_card = int(params.get("card_y", 700))

    if enter == "top":
        yy = lerp(-450, cy_card, back(pr(lt, 0.0, 0.5)))
        place(b, card, cx, yy, 1.0, angle)
    else:
        xx = lerp(-650, cx, back(pr(lt, 0.0, 0.5)))
        place(b, card, xx, cy_card, 1.0, angle)

    if "count_to" in params:
        target = int(params["count_to"])
        n = int(target * eo(pr(lt, 0.2, 1.7)))
        prefix = params.get("count_prefix", "")
        if prefix:
            place(b, text_layer(prefix, "sans", 52, gd), cx - 220, 1085, 1.0, 0.0, eo(pr(lt, 0.2, 0.5)))
        place(b, text_layer(f"{n:,}", "black", 156, wh), cx, 1185, 1.0, 0.0, eo(pr(lt, 0.1, 0.3)))
    else:
        title = params.get("title", "")
        if title:
            place(
                b,
                text_layer(title, "black", int(params.get("title_size", 78)), wh, 3, circ),
                cx,
                1130,
                1.0,
                0.0,
                eo(pr(lt, 0.45, 0.85)),
            )
        sub = params.get("sub", "")
        if sub:
            reveal(b, text_layer(sub, "italic", int(params.get("sub_size", 50)), gd), cx, 1235, eio(pr(lt, 0.85, 1.65)))
    return b


def scene_number_roll(lt: float, params: dict[str, Any], ctx: dict[str, Any]) -> Image.Image:
    """年份＋日期數字滾動（紙卡掉入＋年份滾動＋可選月日滾動＋底部斜體揭曉）。"""
    pal = ctx["palette"]
    bg = parse_color(params.get("bg", "NV"), pal)
    circ = parse_color(params.get("circle", "TL"), pal)
    nv = pal["NV"]
    co = pal["CO"]
    b = solid(bg)
    cx = int(params.get("cx", 480))
    disc(b, cx, 800, int(lerp(0, 420, eo(pr(lt, 0.0, 0.5)))), circ)

    y = lerp(-480, 760, back(pr(lt, 0.1, 0.6)))
    card = paper_card(640, 760, pal["PA"])
    place(b, card, cx, y, 1.0, -4)

    if lt > 0.45:
        y_from = int(params.get("year_from", 1900))
        y_to = int(params.get("year_to", 1937))
        yr = int(lerp(y_from, y_to, eo(pr(lt, 0.55, 1.5))))
        place(b, text_layer(str(yr), "serif", 156, nv), cx, y - 180, 1.0, -4)

        if "day_to" in params:
            d_from = int(params.get("day_from", 1))
            d_to = int(params.get("day_to", 11))
            day_val = int(lerp(d_from, d_to, eo(pr(lt, 0.95, 1.8))))
            month_txt = params.get("month", "")
            if month_txt:
                place(b, text_layer(month_txt, "sans", 56, co), cx - 150, y + 10, 1.0, -4)
            place(b, text_layer(str(day_val), "black", 230, co), cx + 60, y + 18, 1.0, -4)
        elif params.get("mid_text"):
            place(b, text_layer(params["mid_text"], "black", 88, co), cx, y + 20, 1.0, -4, eo(pr(lt, 0.9, 1.3)))

        sub = params.get("sub", "")
        if sub:
            reveal(b, text_layer(sub, "italic", 46, nv), cx, y + 225, eio(pr(lt, 1.6, 2.8)))
    return b


def scene_vs_cards(lt: float, params: dict[str, Any], ctx: dict[str, Any]) -> Image.Image:
    """兩張卡 VS（左卡滑開＋右卡彈入＋下方脈動 VS 徽章，均控制在安全區內）。"""
    pal = ctx["palette"]
    bg = parse_color(params.get("bg", "CO"), pal)
    circ = parse_color(params.get("circle", "IK"), pal)
    nv = pal["NV"]
    co = pal["CO"]
    wh = pal["WH"]
    ik = pal["IK"]
    b = solid(bg)
    disc(b, 470, 790, int(lerp(0, 420, eo(pr(lt, 0.0, 0.4)))), circ)

    # 左卡（安全區內：中心 x=240，寬 390 -> 左 45，右 435）
    xl = lerp(460, 240, eio(pr(lt, 0.0, 0.45)))
    c1 = paper_card(440, 380, pal["PA"])
    place(b, c1, xl, 770, 0.82, -7)
    left_lines = params.get("left", ["A", "B"])
    for idx, txt in enumerate(left_lines[:2]):
        place(b, text_layer(txt, "black", 62, nv), xl, 735 + idx * 78, 0.82, -7)

    # 右卡（安全區內：中心 x=625，寬 430 -> 左 410，右 840 <= 850）
    xr = lerp(1450, 625, back(pr(lt, 0.3, 0.85)))
    c2 = paper_card(440, 480, pal["PA"])
    place(b, c2, xr, 800, 0.96, 5)
    right_top = params.get("right_top", "")
    right_mid = params.get("right_mid", "")
    right_sub = params.get("right_sub", "")
    if right_top:
        place(b, text_layer(right_top, "black", 76, co), xr, 705, 0.96, 5)
    if right_mid:
        place(b, text_layer(right_mid, "serif", 64, nv), xr, 810, 0.96, 5)
    if right_sub:
        place(b, text_layer(right_sub, "italic", 40, nv), xr, 900, 0.96, 5, eo(pr(lt, 0.9, 1.3)))

    place(b, text_layer("VS", "black", 96, wh, 4, ik), 470, 1170, 1.0 + 0.1 * math.sin(lt * 8), 0.0, eo(pr(lt, 0.7, 1.0)))
    return b


def scene_crowd_dots(lt: float, params: dict[str, Any], ctx: dict[str, Any]) -> Image.Image:
    """圓點人群（中央場館紙卡＋內外圓點湧入＋底部主副標）。"""
    pal = ctx["palette"]
    bg = parse_color(params.get("bg", "PU"), pal)
    circ = parse_color(params.get("circle", (70, 32, 108)), pal)
    gd = pal["GD"]
    co = pal["CO"]
    tl = pal["TL"]
    wh = pal["WH"]
    nv = pal["NV"]
    b = solid(bg)
    cx, cy = 480, 740
    vinyl(b, cx, cy, 400, circ, gd)
    place(b, paper_card(440, 320, pal["PA"]), cx, cy, 1.0)

    d = ImageDraw.Draw(b)
    r = random.Random(int(params.get("seed", 9)))
    outer_cols = [gd, co, tl, wh]
    for k in range(300):
        x = cx - 320 + r.random() * 640
        y = cy - 220 + r.random() * 440
        if abs(x - cx) < 225 and abs(y - cy) < 165:
            continue
        pp = pr(lt, k / 300 * 1.5, k / 300 * 1.5 + 0.4)
        if pp <= 0:
            continue
        sx = x + (-1) * math.copysign(420, x - cx) * (1.0 - eo(pp))
        if 40 <= sx <= SAFE_RIGHT and SAFE_TOP <= y <= 1050:
            d.ellipse((sx - 9, y - 9, sx + 9, y + 9), fill=outer_cols[k % 4])

    r2 = random.Random(2)
    inner_cols = [co, nv, tl]
    for k in range(150):
        x = cx - 195 + r2.random() * 390
        y = cy - 135 + r2.random() * 270
        d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=inner_cols[k % 3])

    box_label = params.get("box_label", "SAVOY")
    place(b, text_layer(box_label, "black", 58, nv), cx, cy, 1.0, 0.0, 0.92)
    title = params.get("title", "")
    if title:
        place(b, text_layer(title, "serif", int(params.get("title_size", 112)), gd), cx, 1135, 1.0, 0.0, eo(pr(lt, 0.45, 0.85)))
    sub = params.get("sub", "")
    if sub:
        place(b, text_layer(sub, "sans", 56, wh), cx, 1255, 1.0, 0.0, eo(pr(lt, 0.85, 1.25)))
    return b


def scene_strike_pulse(lt: float, params: dict[str, Any], ctx: dict[str, Any]) -> Image.Image:
    """劃掉＋脈動圓圈（上方紙卡大字被斜線劃掉＋下方脈動圓圈與關鍵字）。"""
    pal = ctx["palette"]
    bg = parse_color(params.get("bg", "NV"), pal)
    nv = pal["NV"]
    co = pal["CO"]
    gd = pal["GD"]
    b = solid(bg)
    cx = 480

    # 上方紙卡（y=490，完全在頂部 230 以下）
    c = paper_card(540, 270, pal["PA"])
    place(b, c, cx, 490, 1.0, -3)
    top_txt = params.get("strike_text", "評審")
    top_size = int(params.get("strike_size", 128 if len(top_txt) <= 2 else 96))
    place(b, text_layer(top_txt, "serif", top_size, nv), cx, 490, 1.0, -3)

    p = eio(pr(lt, 0.45, 0.85))
    if p > 0:
        d = ImageDraw.Draw(b)
        x0, y0, x1, y1 = cx - 230, 585, cx + 230, 395
        d.line((x0, y0, x0 + (x1 - x0) * p, y0 + (y1 - y0) * p), fill=co, width=24)

    # 下方脈動圓圈（y=980）
    py = 980
    for k in range(5):
        ph = (lt * 1.4 - k * 0.25) % 1.0
        if lt > 0.9:
            rr = 115 + ph * 320
            al = int(190 * (1.0 - ph))
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(lay).ellipse((cx - rr, py - rr, cx + rr, py + rr), outline=gd + (al,), width=10)
            b.alpha_composite(lay)

    disc(b, cx, py, 125, gd)
    pulse_txt = params.get("pulse_text", "掌聲")
    pulse_size = int(params.get("pulse_size", 88 if len(pulse_txt) <= 2 else 56))
    place(
        b,
        text_layer(pulse_txt, "black", pulse_size, nv),
        cx,
        py,
        1.0 + 0.06 * math.sin(lt * 14),
        0.0,
        eo(pr(lt, 0.85, 1.15)),
    )
    return b


def scene_question_cta(lt: float, params: dict[str, Any], ctx: dict[str, Any]) -> Image.Image:
    """問題頁＋選項膠囊＋帳號（全部控制在右側安全區 x <= 850 內）。"""
    pal = ctx["palette"]
    bg = parse_color(params.get("bg", "TL"), pal)
    circ = parse_color(params.get("circle", "NV"), pal)
    wh = pal["WH"]
    ik = pal["IK"]
    b = solid(bg)
    cx = 460
    vinyl(b, cx, 710, 370, circ, bg)

    sym = params.get("symbol", "？")
    sym_size = int(params.get("symbol_size", 360 if len(sym) <= 1 else 160))
    place(
        b,
        text_layer(sym, "black", sym_size, wh),
        cx,
        695,
        1.0 + 0.04 * math.sin(lt * 6),
        0.0,
        eo(pr(lt, 0.0, 0.4)),
    )

    options = params.get("options", [])
    if len(options) == 2:
        # 兩個膠囊並排，寬 360，中心 260 與 650 -> 右緣 830 <= 850（安全區內）
        xs = [260, 650]
        pw = 360
        for k, (tx, x) in enumerate(zip(options, xs)):
            p = back(pr(lt, 0.6 + k * 0.3, 1.0 + k * 0.3))
            cap = Image.new("RGBA", (pw, 104), (0, 0, 0, 0))
            ImageDraw.Draw(cap).rounded_rectangle((0, 0, pw - 1, 103), 52, fill=ik + (255,))
            place(b, cap, x, 1105, p)
            place(b, text_layer(tx, "sans", 40, wh), x, 1105, p)
    elif len(options) == 1:
        p = back(pr(lt, 0.6, 1.0))
        cap = Image.new("RGBA", (480, 104), (0, 0, 0, 0))
        ImageDraw.Draw(cap).rounded_rectangle((0, 0, 479, 103), 52, fill=ik + (255,))
        place(b, cap, cx, 1105, p)
        place(b, text_layer(options[0], "sans", 42, wh), cx, 1105, p)

    handle = params.get("handle", "@socialdance101")
    if handle:
        place(b, text_layer(handle, "sans", 44, wh), cx, 1245, 1.0, 0.0, eo(pr(lt, 1.5, 1.9)))
    return b


def scene_big_word(lt: float, params: dict[str, Any], ctx: dict[str, Any]) -> Image.Image:
    """單字大標加小字（唱片背景＋紙卡或大字彈入＋副標＋斜體揭曉）。"""
    pal = ctx["palette"]
    bg = parse_color(params.get("bg", "PU"), pal)
    circ = parse_color(params.get("circle", "NV"), pal)
    wh = pal["WH"]
    gd = pal["GD"]
    nv = pal["NV"]
    b = solid(bg)
    cx = 480

    p = back(pr(lt, 0.0, 0.5))
    vinyl(b, cx, 730, int(370 * p), circ, bg)

    use_card = params.get("card", False)
    word = params.get("word", "")
    word_size = int(params.get("word_size", 160 if len(word) <= 3 else 118))

    if use_card:
        c = paper_card(620, 360, pal["PA"])
        yy = lerp(-360, 730, back(pr(lt, 0.1, 0.55)))
        place(b, c, cx, yy, 1.0, float(params.get("angle", -3)))
        place(b, text_layer(word, "black", word_size, nv), cx, yy, 1.0, float(params.get("angle", -3)))
    else:
        sc = lerp(1.5, 1.0, eo(pr(lt, 0.25, 0.6)))
        place(b, text_layer(word, "black", word_size, wh, 3, circ), cx, 730, sc, 0.0, eo(pr(lt, 0.2, 0.5)))

    caption = params.get("caption", "")
    if caption:
        place(b, text_layer(caption, "serif", int(params.get("caption_size", 64)), gd), cx, 1110, 1.0, 0.0, eo(pr(lt, 0.55, 0.95)))
    sub = params.get("sub", "")
    if sub:
        sub_col = parse_color(params.get("sub_color", "NV" if is_light_color(bg) else "WH"), pal)
        reveal(b, text_layer(sub, "italic", int(params.get("sub_size", 50)), sub_col), cx, 1225, eio(pr(lt, 0.9, 1.7)))
    return b


def scene_drum_beat(lt: float, params: dict[str, Any], ctx: dict[str, Any]) -> Image.Image:
    """鼓組節拍（為 b2_05 Chick Webb 鼓手場景保留）。"""
    pal = ctx["palette"]
    bg = parse_color(params.get("bg", "IK"), pal)
    circ = parse_color(params.get("circle", (46, 46, 56)), pal)
    co = pal["CO"]
    pa = pal["PA"]
    wh = pal["WH"]
    gd = pal["GD"]
    b = solid(bg)
    cx = 480
    vinyl(b, cx, 770, 380, circ, co)

    p = back(pr(lt, 0.0, 0.5))
    beat = lt % 0.5
    sq = max(0.0, 1.0 - beat / 0.12) if lt > 0.5 else 0.0

    # 畫鼓身
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    cy = 770 + int((1.0 - p) * -450)
    w = 300
    hgt = 210 * (1.0 - 0.08 * sq)
    d.rectangle((cx - w, cy, cx + w, cy + hgt), fill=co + (255,))
    for k in range(-4, 5):
        d.line(
            (cx + k * 60, cy, cx + k * 60 + (28 if k % 2 else -28), cy + hgt),
            fill=pa + (180,),
            width=5,
        )
    d.ellipse((cx - w, cy + hgt - 55, cx + w, cy + hgt + 55), fill=co + (255,))
    d.ellipse((cx - w, cy - 64, cx + w, cy + 64), fill=pa + (255,), outline=(200, 190, 170, 255), width=10)
    b.alpha_composite(lay)

    if lt > 0.5:
        db = ImageDraw.Draw(b)
        for sgn in (-1, 1):
            x0 = cx + sgn * 220
            y0 = 620
            db.line((x0 + sgn * 36, y0 - 150 + 55 * sq, x0 - sgn * 72, y0 + 10), fill=pa, width=15)

    title = params.get("title", "CHICK WEBB")
    sub = params.get("sub", "鼓手")
    reveal(b, text_layer(title, "black", 104, wh), cx, 1140, eio(pr(lt, 0.5, 1.3)))
    if sub:
        place(b, text_layer(sub, "serif", 68, gd), cx, 1255, 1.0, 0.0, eo(pr(lt, 1.1, 1.5)))
    return b


SCENE_REGISTRY = {
    "stamp_title": scene_stamp_title,
    "photo_card": scene_photo_card,
    "number_roll": scene_number_roll,
    "vs_cards": scene_vs_cards,
    "crowd_dots": scene_crowd_dots,
    "strike_pulse": scene_strike_pulse,
    "question_cta": scene_question_cta,
    "big_word": scene_big_word,
    "drum_beat": scene_drum_beat,
}
