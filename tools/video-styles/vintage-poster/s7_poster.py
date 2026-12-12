"""S7 復古海報印刷（Vintage Poster / Risograph）共用渲染引擎。

嚴格遵守 docs/video-styles/07-vintage-poster-print.md：
- 一集只用 S7（不混 S1 紙卡/書寫體、不混 S2 剪報/膠帶）。
- 照片一律轉灰階 posterize 拆 2–3 色油墨色版，以 multiply（色彩相乘）疊在米色紙底上，
  搭配 3–6 px 印刷錯版位移與油墨顆粒；不留照片原色、無漸層、無光暈。
- Art Deco 展示字（Bebas Neue / Poiret One / Limelight）＋中文宋體/黑體海報式大標。
- 下緣同色帶雙語字幕（使用同一組油墨色＋米白紙色）。
- 內建「色版 0.6 秒逐層印上來」轉場（滾筒由上往下刷印／網點填滿）與標題字距展開動畫。
"""

from __future__ import annotations

import math
import os
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
HERE = Path(__file__).resolve().parent
FONTS_DIR = HERE / "fonts"


def _hex_rgb(code: str) -> Tuple[int, int, int]:
    c = code.lstrip("#")
    return (int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16))


@dataclass(frozen=True)
class S7Palette:
    key: str
    label: str
    paper: str
    inks: Tuple[str, ...]          # 2 or 3 ink hex colors, ordered light -> dark
    band_ink_idx: int              # which ink fills the bottom subtitle band
    title_primary_idx: int         # dark/structural ink for primary title
    title_accent_idx: int          # accent ink for misregistration & highlights
    offsets: Tuple[Tuple[int, int], ...]  # per-plate (dx, dy) in 3-6px range

    @property
    def paper_rgb(self) -> Tuple[int, int, int]:
        return _hex_rgb(self.paper)

    @property
    def inks_rgb(self) -> Tuple[Tuple[int, int, int], ...]:
        return tuple(_hex_rgb(c) for c in self.inks)


PALETTES: Dict[str, S7Palette] = {
    "A": S7Palette(
        key="A",
        label="A. Riso 螢光粉 #FF48B0 ＋ 藍 #0078BF",
        paper="#F3EBDC",
        inks=("#FF48B0", "#0078BF"),
        band_ink_idx=1,
        title_primary_idx=1,
        title_accent_idx=0,
        offsets=((4, 3), (-4, -3)),
    ),
    "B": S7Palette(
        key="B",
        label="B. 年代感深綠 #1E4D3B ＋ 芥末黃 #D9A438 ＋ 磚紅 #B8432E",
        paper="#F2E8D5",
        inks=("#D9A438", "#B8432E", "#1E4D3B"),
        band_ink_idx=2,
        title_primary_idx=2,
        title_accent_idx=1,
        offsets=((5, 3), (-4, 4), (-3, -4)),
    ),
    "C": S7Palette(
        key="C",
        label="C. 海軍藍 #1B365D ＋ 暖橘 #E86A2C ＋ 米白 #F5EFE2",
        paper="#F5EFE2",
        inks=("#E86A2C", "#1B365D"),
        band_ink_idx=1,
        title_primary_idx=1,
        title_accent_idx=0,
        offsets=((5, 3), (-4, -3)),
    ),
}


def _find_font(candidates: Sequence[str], size: int) -> ImageFont.FreeTypeFont:
    for p in candidates:
        expanded = os.path.expanduser(p)
        if os.path.isfile(expanded):
            return ImageFont.truetype(expanded, size)
    raise FileNotFoundError(f"找不到可用字體：{candidates}")


def font_deco_bold(size: int) -> ImageFont.FreeTypeFont:
    return _find_font(
        [
            str(FONTS_DIR / "BebasNeue-Regular.ttf"),
            str(FONTS_DIR / "Limelight-Regular.ttf"),
            "/System/Library/Fonts/Supplemental/Didot.ttc",
        ],
        size,
    )


def font_deco_thin(size: int) -> ImageFont.FreeTypeFont:
    return _find_font(
        [
            str(FONTS_DIR / "PoiretOne-Regular.ttf"),
            str(FONTS_DIR / "BebasNeue-Regular.ttf"),
        ],
        size,
    )


def font_deco_display(size: int) -> ImageFont.FreeTypeFont:
    return _find_font(
        [
            str(FONTS_DIR / "Limelight-Regular.ttf"),
            str(FONTS_DIR / "BebasNeue-Regular.ttf"),
        ],
        size,
    )


def font_cjk_serif_black(size: int) -> ImageFont.FreeTypeFont:
    return _find_font(
        [
            "~/Library/Fonts/NotoSerifCJKtc-Black.otf",
            "~/Library/Fonts/NotoSerifCJKtc-Bold.otf",
            "/System/Library/Fonts/ヒラギノ明朝 ProN.ttc",
        ],
        size,
    )


def font_cjk_serif_bold(size: int) -> ImageFont.FreeTypeFont:
    return _find_font(
        [
            "~/Library/Fonts/NotoSerifCJKtc-Bold.otf",
            "~/Library/Fonts/NotoSerifCJKtc-SemiBold.otf",
            "~/Library/Fonts/NotoSerifCJKtc-Medium.otf",
        ],
        size,
    )


def font_cjk_sans_bold(size: int) -> ImageFont.FreeTypeFont:
    return _find_font(
        [
            "~/Library/Fonts/NotoSansCJKtc-Bold.otf",
            "~/Library/Fonts/NotoSansCJKtc-Black.otf",
            "/System/Library/Fonts/PingFang.ttc",
        ],
        size,
    )


def font_cjk_sans_regular(size: int) -> ImageFont.FreeTypeFont:
    return _find_font(
        [
            "~/Library/Fonts/NotoSansCJKtc-Medium.otf",
            "~/Library/Fonts/NotoSansCJKtc-Regular.otf",
            "/System/Library/Fonts/PingFang.ttc",
        ],
        size,
    )


def font_en_sub(size: int) -> ImageFont.FreeTypeFont:
    return _find_font(
        [
            "~/Library/Fonts/Inter-VariableFont_opsz,wght.ttf",
            "~/Library/Fonts/DejaVuSans.ttf",
            "/System/Library/Fonts/Helvetica.ttc",
        ],
        size,
    )


def ease_out_cubic(x: float) -> float:
    x = min(max(x, 0.0), 1.0)
    return 1.0 - (1.0 - x) ** 3


def build_grain_bank(width: int = W, height: int = H, count: int = 3, seed: int = 7) -> List[np.ndarray]:
    """預先算好的油墨顆粒雜訊圖（0.76..1.0 float32），渲染時循環使用。"""
    rng = np.random.default_rng(seed)
    bank = []
    for _ in range(count):
        # 2x upsampled grain for authentic Riso ink speckle
        small = rng.uniform(0.76, 1.0, size=(height // 2, width // 2)).astype(np.float32)
        g = np.repeat(np.repeat(small, 2, axis=0), 2, axis=1)
        bank.append(g[:height, :width])
    return bank


def build_paper_texture(width: int = W, height: int = H, seed: int = 19) -> np.ndarray:
    """細微紙張纖維明暗（0.96..1.00 float32），維持平塗印刷紙底質感，無漸層。"""
    rng = np.random.default_rng(seed)
    fine = rng.uniform(0.965, 1.0, size=(height, width)).astype(np.float32)
    return fine


def build_halftone_screen(width: int = W, height: int = H, cell: int = 8) -> np.ndarray:
    """45 度印刷網點閾值矩陣（0..1），用於色版印刷過渡與細膩油墨質感。"""
    yy, xx = np.mgrid[0:height, 0:width].astype(np.float32)
    ang = math.radians(45.0)
    rx = (xx * math.cos(ang) - yy * math.sin(ang)) / cell
    ry = (xx * math.sin(ang) + yy * math.cos(ang)) / cell
    dx = (rx - np.floor(rx)) - 0.5
    dy = (ry - np.floor(ry)) - 0.5
    dist = np.sqrt(dx * dx + dy * dy) / 0.7072
    return np.clip(dist, 0.0, 1.0).astype(np.float32)


def shift_mask(mask: np.ndarray, dx: int, dy: int) -> np.ndarray:
    """無插值純平移，保持印刷油墨邊緣銳利。"""
    if dx == 0 and dy == 0:
        return mask
    out = np.zeros_like(mask)
    h, w = mask.shape
    src_y0 = max(0, -dy)
    src_y1 = min(h, h - dy)
    dst_y0 = max(0, dy)
    dst_y1 = dst_y0 + (src_y1 - src_y0)

    src_x0 = max(0, -dx)
    src_x1 = min(w, w - dx)
    dst_x0 = max(0, dx)
    dst_x1 = dst_x0 + (src_x1 - src_x0)

    if src_y1 > src_y0 and src_x1 > src_x0:
        out[dst_y0:dst_y1, dst_x0:dst_x1] = mask[src_y0:src_y1, src_x0:src_x1]
    return out


def plate_print_reveal(
    mask: np.ndarray,
    progress: float,
    mode: str = "roller",
    screen: Optional[np.ndarray] = None,
) -> np.ndarray:
    """色版 0.6 秒「印上來」轉場遮罩。

    - mode='roller'：模擬印刷滾筒從上到下刷印，邊緣帶 48px 網點過渡（非柔和漸層）。
    - mode='halftone'：整版由網點逐漸填滿。
    """
    p = min(max(progress, 0.0), 1.0)
    if p <= 0.0:
        return np.zeros_like(mask)
    if p >= 1.0:
        return mask

    h, w = mask.shape
    if mode == "halftone":
        scr = screen if screen is not None else build_halftone_screen(w, h, cell=10)
        gate = (scr <= p).astype(np.float32)
        return mask * gate

    # roller top-down with crisp halftone edge band
    band = 56
    cut = int((h + band) * p)
    gate = np.zeros((h, w), dtype=np.float32)
    solid_end = max(0, min(h, cut - band))
    if solid_end > 0:
        gate[:solid_end, :] = 1.0
    edge_start = solid_end
    edge_end = max(edge_start, min(h, cut))
    if edge_end > edge_start:
        scr = screen if screen is not None else build_halftone_screen(w, h, cell=8)
        row_t = np.linspace(1.0, 0.0, edge_end - edge_start, dtype=np.float32)[:, None]
        gate[edge_start:edge_end, :] = (scr[edge_start:edge_end, :] <= row_t).astype(np.float32)
    return mask * gate


def multiply_ink(
    canvas: np.ndarray,
    mask: np.ndarray,
    ink_rgb: Tuple[int, int, int],
    strength: float = 0.94,
) -> np.ndarray:
    """將單一油墨色版以 multiply（色彩相乘）疊印到紙底上。"""
    ink = np.array(ink_rgb, dtype=np.float32) / 255.0
    alpha = np.clip(mask * strength, 0.0, 1.0)[:, :, None]
    # Multiply blending: out = canvas * (1 - alpha + alpha * ink)
    return canvas * (1.0 - alpha * (1.0 - ink[None, None, :]))


def fit_crop_photo(photo_path: str | Path, target_w: int, target_h: int, focus_x: float = 0.45, focus_y: float = 0.48) -> Image.Image:
    """依目標比例裁切照片（focus_x/y 決定主體偏移，保留低地平線與大片天空）。"""
    im = Image.open(photo_path).convert("RGB")
    sw, sh = im.size
    target_ratio = target_w / target_h
    src_ratio = sw / sh
    if src_ratio > target_ratio:
        new_w = int(sh * target_ratio)
        max_x = sw - new_w
        x0 = int(max_x * min(max(focus_x, 0.0), 1.0))
        im = im.crop((x0, 0, x0 + new_w, sh))
    else:
        new_h = int(sw / target_ratio)
        max_y = sh - new_h
        y0 = int(max_y * min(max(focus_y, 0.0), 1.0))
        im = im.crop((0, y0, sw, y0 + new_h))
    return im.resize((target_w, target_h), Image.Resampling.LANCZOS)


def posterize_photo_to_plates(
    photo_img: Image.Image,
    num_inks: int,
    screen: Optional[np.ndarray] = None,
) -> List[np.ndarray]:
    """照片 → 灰階 → 區塊平滑 → 2–3 階平面色塊（posterize）→ 各油墨色版遮罩（0..1 float32）。

    絕不保留原色、無連續灰階漸層：
    - 2 色油墨（例如 Riso 粉＋藍、海軍藍＋暖橘）：
      * 最亮區（天空/高光）留白露出米色紙底
      * 中亮調（建築立面、紅磚中調、廣場）→ 油墨 1（亮/暖色版）
      * 暗調＋建築線條結構 → 油墨 2（深色版，並與部分中暗調重疊產生 multiply 雙色深影）
    - 3 色油墨（例如 芥末黃＋磚紅＋深綠）：
      * 最亮區留米色紙底
      * 亮中調（天空雲層、地面受光面）→ 油墨 1（芥末黃）
      * 中調（紅磚建築、屋簷、列車主體）→ 油墨 2（磚紅）
      * 深調＋結構陰影 → 油墨 3（深綠）
    """
    gray_im = photo_img.convert("L")
    # 輕微中值＋平滑去除碎雜訊，呈現平面印刷色塊感
    smooth = gray_im.filter(ImageFilter.MedianFilter(size=5)).filter(ImageFilter.GaussianBlur(radius=0.8))
    g = np.asarray(smooth, dtype=np.float32)

    # 穩健對比拉伸（2% ~ 98% 分位數），避免過曝或死黑
    lo, hi = np.percentile(g, [2.0, 98.0])
    if hi - lo < 10.0:
        lo, hi = 0.0, 255.0
    norm = np.clip((g - lo) / (hi - lo), 0.0, 1.0)

    # 計算建築輪廓邊緣（Sobel magnitude），壓進最深油墨版增強海報雕刻感
    gx = np.abs(np.diff(norm, axis=1, prepend=norm[:, :1]))
    gy = np.abs(np.diff(norm, axis=0, prepend=norm[:1, :]))
    edge = np.clip((gx + gy) * 3.8, 0.0, 1.0)
    edge_mask = (edge > 0.34).astype(np.float32)

    h, w = norm.shape
    scr = screen[:h, :w] if screen is not None else build_halftone_screen(w, h, cell=7)

    if num_inks == 2:
        # Plate 0 (light/accent ink): mid-tones (0.22..0.72) + subtle halftone into sky highlights (0.72..0.82)
        p0_solid = ((norm >= 0.22) & (norm < 0.70)).astype(np.float32)
        p0_half = ((norm >= 0.70) & (norm < 0.80) & (scr < 0.38)).astype(np.float32)
        # Heavy shadow overlap so multiply produces deep rich overprint
        p0_over = ((norm < 0.22) & (scr < 0.65)).astype(np.float32)
        plate0 = np.clip(p0_solid * 0.92 + p0_half * 0.85 + p0_over * 0.75, 0.0, 1.0)

        # Plate 1 (dark/structural ink): darks (<0.42) + halftone mid-darks (0.42..0.54) + crisp architectural edges
        p1_solid = (norm < 0.42).astype(np.float32)
        p1_half = ((norm >= 0.42) & (norm < 0.54) & (scr < 0.42)).astype(np.float32)
        plate1 = np.clip(np.maximum(p1_solid * 0.96, np.maximum(p1_half * 0.88, edge_mask * 0.90)), 0.0, 1.0)
        return [plate0, plate1]

    # 3-ink posterization (e.g. Mustard + Brick Red + Deep Green)
    # Plate 0 (Mustard): bright-mid tones (0.52..0.80) + light highlight halftone
    p0_solid = ((norm >= 0.50) & (norm < 0.78)).astype(np.float32)
    p0_half = ((norm >= 0.78) & (norm < 0.87) & (scr < 0.32)).astype(np.float32)
    plate0 = np.clip(p0_solid * 0.92 + p0_half * 0.82, 0.0, 1.0)

    # Plate 1 (Brick Red): architectural mid-tones (0.25..0.58)
    p1_solid = ((norm >= 0.24) & (norm < 0.56)).astype(np.float32)
    p1_half = ((norm >= 0.56) & (norm < 0.64) & (scr < 0.36)).astype(np.float32)
    plate1 = np.clip(p1_solid * 0.92 + p1_half * 0.82, 0.0, 1.0)

    # Plate 2 (Deep Green): dark shadows (<0.32) + structural edges
    p2_solid = (norm < 0.32).astype(np.float32)
    p2_half = ((norm >= 0.32) & (norm < 0.42) & (scr < 0.38)).astype(np.float32)
    plate2 = np.clip(np.maximum(p2_solid * 0.96, np.maximum(p2_half * 0.85, edge_mask * 0.92)), 0.0, 1.0)
    return [plate0, plate1, plate2]


def _draw_spaced_text(
    draw: ImageDraw.ImageDraw,
    text: str,
    cx: float,
    y: float,
    font: ImageFont.FreeTypeFont,
    fill: int,
    tracking: float = 0.0,
    align: str = "c",
) -> float:
    """繪製可調字距的文字（用於 Art Deco 大寫加寬字距與展開動畫）。"""
    widths = [draw.textlength(ch, font=font) for ch in text]
    total_w = sum(widths) + tracking * max(0, len(text) - 1)
    if align == "c":
        x = cx - total_w / 2.0
    elif align == "r":
        x = cx - total_w
    else:
        x = cx
    for ch, cw in zip(text, widths):
        draw.text((x, y), ch, font=font, fill=fill)
        x += cw + tracking
    return total_w


def _draw_deco_sun_arch(
    draw_accent: ImageDraw.ImageDraw,
    draw_dark: ImageDraw.ImageDraw,
    frame_box: Tuple[int, int, int, int],
    t_local: float = 0.0,
) -> None:
    """在海報主視覺上方天空加上 Art Deco 太陽圓盤與細放射飾線（純單色油墨，無漸層）。"""
    x0, y0, x1, y1 = frame_box
    cx = int(x0 + (x1 - x0) * 0.78)
    cy = int(y0 + 165)
    r = 76
    # 太陽圓盤（主亮色版）
    draw_accent.ellipse((cx - r, cy - r, cx + r, cy + r), fill=235)
    # 細 Art Deco 雙同心環（深色版）
    draw_dark.ellipse((cx - r - 14, cy - r - 14, cx + r + 14, cy + r + 14), outline=210, width=3)
    # 幾何短射線（隨時間微幅旋轉，符合 S7 規格書「海報裡的小元素動」）
    rot = t_local * 0.12
    for i in range(12):
        ang = rot + i * (2.0 * math.pi / 12.0)
        r1 = r + 24
        r2 = r + 48
        px0 = cx + math.cos(ang) * r1
        py0 = cy + math.sin(ang) * r1
        px1 = cx + math.cos(ang) * r2
        py1 = cy + math.sin(ang) * r2
        if x0 + 12 < px1 < x1 - 12 and y0 + 12 < py1 < y1 - 12:
            draw_dark.line((px0, py0, px1, py1), fill=200, width=3)


def _draw_deco_corner_frame(draw: ImageDraw.ImageDraw, box: Tuple[int, int, int, int], width: int = 5) -> None:
    """Art Deco 階梯狀海報雙邊框。"""
    x0, y0, x1, y1 = box
    draw.rectangle((x0, y0, x1, y1), outline=245, width=width)
    inset = 12
    draw.rectangle((x0 + inset, y0 + inset, x1 - inset, y1 - inset), outline=220, width=2)
    # Art Deco stepped corners
    step = 26
    for sx, sy, dx, dy in [
        (x0, y0, 1, 1),
        (x1, y0, -1, 1),
        (x0, y1, 1, -1),
        (x1, y1, -1, -1),
    ]:
        draw.rectangle(
            (
                min(sx, sx + dx * step),
                min(sy, sy + dy * step),
                max(sx, sx + dx * step),
                max(sy, sy + dy * step),
            ),
            fill=245,
        )
        draw.rectangle(
            (
                min(sx + dx * 8, sx + dx * (step - 6)),
                min(sy + dy * 8, sy + dy * (step - 6)),
                max(sx + dx * 8, sx + dx * (step - 6)),
                max(sy + dy * 8, sy + dy * (step - 6)),
            ),
            fill=0,
        )


@dataclass
class PosterScene:
    channel_zh: str
    channel_en: str
    issue_tag: str
    en_banner: str
    zh_title: str
    zh_subtitle: str
    photo_path: str
    photo_credit: str
    info_left: str
    info_center: str
    info_right: str
    sub_zh: str
    sub_en: str
    focus_x: float = 0.25
    focus_y: float = 0.42
    show_sun_deco: bool = True


class S7PosterRenderer:
    """S7 復古海報印刷渲染器（支援靜態挑色圖與 30fps 動態影片）。"""

    def __init__(self, palette_key: str = "A", seed: int = 7) -> None:
        if palette_key not in PALETTES:
            raise ValueError(f"未知配色代碼：{palette_key}，可用：{list(PALETTES)}")
        self.palette = PALETTES[palette_key]
        self.grain_bank = build_grain_bank(W, H, count=3, seed=seed)
        self.paper_tex = build_paper_texture(W, H, seed=seed + 11)
        self.screen = build_halftone_screen(W, H, cell=7)
        self._photo_cache: Dict[Tuple[str, int, int, float, float], List[np.ndarray]] = {}

    def _get_photo_plates(self, scene: PosterScene, pw: int, ph: int) -> List[np.ndarray]:
        key = (scene.photo_path, pw, ph, scene.focus_x, scene.focus_y)
        if key not in self._photo_cache:
            cropped = fit_crop_photo(scene.photo_path, pw, ph, scene.focus_x, scene.focus_y)
            self._photo_cache[key] = posterize_photo_to_plates(
                cropped,
                num_inks=len(self.palette.inks),
                screen=self.screen,
            )
        return self._photo_cache[key]

    def render_frame(
        self,
        scene: PosterScene,
        t_local: float = 9.0,
        frame_idx: int = 0,
        plate_step_sec: float = 0.6,
        reveal_mode: str = "roller",
    ) -> Image.Image:
        """渲染單一幀（1080×1920 RGB PIL Image）。

        - t_local >= num_inks * plate_step_sec 時為所有色版完全印完的完整靜態海報。
        - 0 <= t_local < num_inks * plate_step_sec 時呈現「色版 0.6 秒逐層印上來」轉場。
        """
        pal = self.palette
        n_inks = len(pal.inks)

        # 1. 建立每個油墨色版的 A8 單色畫布（0..255）
        plate_imgs = [Image.new("L", (W, H), 0) for _ in range(n_inks)]
        draws = [ImageDraw.Draw(im) for im in plate_imgs]

        d_dark = draws[pal.title_primary_idx]
        d_accent = draws[pal.title_accent_idx]
        # 若為 3 色油墨，第 0 版為亮暖底（如芥末黃）
        d_light = draws[0]

        # 2. 海報外框與頂部刊頭
        margin_x = 56
        top_rule_y = 104
        d_dark.line((margin_x, top_rule_y, W - margin_x, top_rule_y), fill=245, width=4)
        d_accent.line((margin_x, top_rule_y + 8, W - margin_x, top_rule_y + 8), fill=220, width=2)

        f_kicker_zh = font_cjk_sans_bold(28)
        f_kicker_en = font_deco_bold(32)
        d_dark.text((margin_x, 58), f"{scene.channel_zh}  ·  {scene.channel_en}", font=f_kicker_zh, fill=245)
        _draw_spaced_text(d_accent, scene.issue_tag, W - margin_x, 54, f_kicker_en, fill=245, tracking=5, align="r")

        # 3. Art Deco 英文展示字大標（字距由緊到鬆展開）
        track_p = ease_out_cubic((t_local - 0.15) / 0.85)
        en_tracking = 4.0 + 14.0 * track_p
        f_en_banner = font_deco_bold(114)
        _draw_spaced_text(d_accent, scene.en_banner.upper(), W / 2, 134, f_en_banner, fill=225, tracking=en_tracking, align="c")
        _draw_spaced_text(d_dark, scene.en_banner.upper(), W / 2, 134, f_en_banner, fill=240, tracking=en_tracking, align="c")

        # Art Deco 拱形／雙飾線分隔
        arch_y = 264
        d_dark.line((margin_x, arch_y, W / 2 - 140, arch_y), fill=235, width=3)
        d_dark.line((W / 2 + 140, arch_y, W - margin_x, arch_y), fill=235, width=3)
        # 中央菱形 Art Deco 飾徽
        cx_mid = W // 2
        d_accent.polygon(
            [(cx_mid, arch_y - 12), (cx_mid + 18, arch_y), (cx_mid, arch_y + 12), (cx_mid - 18, arch_y)],
            fill=245,
        )
        d_dark.polygon(
            [(cx_mid - 95, arch_y - 6), (cx_mid - 83, arch_y), (cx_mid - 95, arch_y + 6), (cx_mid - 107, arch_y)],
            fill=235,
        )
        d_dark.polygon(
            [(cx_mid + 95, arch_y - 6), (cx_mid + 107, arch_y), (cx_mid + 95, arch_y + 6), (cx_mid + 83, arch_y)],
            fill=235,
        )

        # 4. 中文海報宋體大標＋副標
        f_zh_main = font_cjk_serif_black(142)
        zh_track = 10.0 + 18.0 * track_p
        _draw_spaced_text(d_dark, scene.zh_title, W / 2, 286, f_zh_main, fill=250, tracking=zh_track, align="c")
        # 亮色版錯版投影感（純油墨版疊印，靠整體 plate offset 呈現錯版）
        _draw_spaced_text(d_light, scene.zh_title, W / 2, 286, f_zh_main, fill=110 if n_inks == 3 else 135, tracking=zh_track, align="c")

        f_zh_sub = font_cjk_serif_bold(36)
        _draw_spaced_text(d_accent, scene.zh_subtitle, W / 2, 466, f_zh_sub, fill=245, tracking=6, align="c")

        # 5. 中間主視覺海報框（照片灰階 posterize 拆 2–3 色版）
        frame_box = (margin_x, 538, W - margin_x, 1468)
        fx0, fy0, fx1, fy1 = frame_box
        pw, ph = fx1 - fx0, fy1 - fy0
        photo_plates = self._get_photo_plates(scene, pw, ph)

        # 將照片色版貼入對應油墨版
        plate_arrays = [np.asarray(im, dtype=np.float32) / 255.0 for im in plate_imgs]
        for idx in range(n_inks):
            plate_arrays[idx][fy0:fy1, fx0:fx1] = np.maximum(
                plate_arrays[idx][fy0:fy1, fx0:fx1],
                photo_plates[idx],
            )

        # 在照片框上再疊 Art Deco 太陽飾徽與雙層海報框線
        deco_imgs = [Image.new("L", (W, H), 0) for _ in range(n_inks)]
        deco_draws = [ImageDraw.Draw(im) for im in deco_imgs]
        if scene.show_sun_deco:
            _draw_deco_sun_arch(
                deco_draws[0],  # light/warm ink for sun disc
                deco_draws[pal.title_primary_idx],
                frame_box,
                t_local=t_local,
            )
        _draw_deco_corner_frame(deco_draws[pal.title_primary_idx], frame_box, width=5)

        # 6. 照片出處小字（Wikimedia Commons 作者＋授權）與海報下緣資訊列
        f_credit = font_cjk_sans_regular(19)
        deco_draws[pal.title_primary_idx].text(
            (fx0, fy1 + 12),
            scene.photo_credit,
            font=f_credit,
            fill=210,
        )

        # 下方海報資訊列（年份、地點、站點）
        info_top = 1520
        info_bot = 1626
        dd = deco_draws[pal.title_primary_idx]
        da = deco_draws[pal.title_accent_idx]
        dd.line((margin_x, info_top, W - margin_x, info_top), fill=235, width=3)
        dd.line((margin_x, info_bot, W - margin_x, info_bot), fill=235, width=3)
        # 兩條垂直分割線
        col1_x = margin_x + 270
        col2_x = W - margin_x - 270
        dd.line((col1_x, info_top + 12, col1_x, info_bot - 12), fill=210, width=2)
        dd.line((col2_x, info_top + 12, col2_x, info_bot - 12), fill=210, width=2)

        f_info_big = font_deco_bold(44)
        f_info_zh = font_cjk_serif_bold(32)
        f_info_right = font_deco_bold(42)
        _draw_spaced_text(da, scene.info_left, (margin_x + col1_x) / 2, info_top + 28, f_info_big, fill=245, tracking=3, align="c")
        _draw_spaced_text(dd, scene.info_center, W / 2, info_top + 34, f_info_zh, fill=245, tracking=4, align="c")
        _draw_spaced_text(da, scene.info_right, (col2_x + W - margin_x) / 2, info_top + 30, f_info_right, fill=245, tracking=4, align="c")

        for idx in range(n_inks):
            deco_arr = np.asarray(deco_imgs[idx], dtype=np.float32) / 255.0
            plate_arrays[idx] = np.maximum(plate_arrays[idx], deco_arr)

        # 7. 色版逐層 0.6 秒「印上來」＋ 3–6 px 錯版位移（含微幅呼吸錯位）＋ 油墨顆粒
        grain = self.grain_bank[frame_idx % len(self.grain_bank)]
        breathe = math.sin(t_local * 2.0)

        paper_rgb = np.array(pal.paper_rgb, dtype=np.float32) / 255.0
        canvas = np.ones((H, W, 3), dtype=np.float32) * paper_rgb[None, None, :]
        canvas *= self.paper_tex[:, :, None]

        for idx in range(n_inks):
            # 模擬印刷機滾筒均速送紙，每版精準 0.6 秒逐層印上來
            p_prog = min(max((t_local - idx * plate_step_sec) / plate_step_sec, 0.0), 1.0)
            m = plate_print_reveal(plate_arrays[idx], p_prog, mode=reveal_mode, screen=self.screen)
            # 乘上油墨顆粒（讓色塊有孔版印刷的真實墨點）
            m = m * grain
            base_dx, base_dy = pal.offsets[idx]
            # 靜態完整圖（t_local 很大）與動態呼吸錯位都維持在 3–6px 規範內
            dyn_dx = int(round(base_dx + (1.0 if idx % 2 == 0 else -1.0) * breathe))
            dyn_dy = int(round(base_dy))
            m = shift_mask(m, dyn_dx, dyn_dy)
            canvas = multiply_ink(canvas, m, pal.inks_rgb[idx], strength=0.94)

        # 8. 下緣同色帶雙語字幕（使用同一組油墨色，文字反白為米白紙色）
        band_y0 = 1658
        band_ink = np.array(pal.inks_rgb[pal.band_ink_idx], dtype=np.float32) / 255.0
        # 色帶也帶輕微油墨顆粒，與海報一體印刷
        band_mask = np.zeros((H, W), dtype=np.float32)
        band_mask[band_y0:, :] = 1.0 * (0.90 + 0.10 * grain[band_y0:, :])
        canvas = multiply_ink(canvas, band_mask, pal.inks_rgb[pal.band_ink_idx], strength=0.98)

        out_img = Image.fromarray((np.clip(canvas, 0.0, 1.0) * 255.0).astype(np.uint8), mode="RGB")
        draw_sub = ImageDraw.Draw(out_img)

        # 色帶頂部細米白雙線
        paper_fill = pal.paper_rgb
        draw_sub.line((margin_x, band_y0 + 14, W - margin_x, band_y0 + 14), fill=paper_fill, width=2)

        f_sub_zh = font_cjk_sans_bold(42 if len(scene.sub_zh) <= 20 else 36)
        f_sub_en = font_en_sub(27)
        zh_w = draw_sub.textlength(scene.sub_zh, font=f_sub_zh)
        en_w = draw_sub.textlength(scene.sub_en, font=f_sub_en)
        draw_sub.text(((W - zh_w) / 2, band_y0 + 54), scene.sub_zh, font=f_sub_zh, fill=paper_fill)
        draw_sub.text(((W - en_w) / 2, band_y0 + 124), scene.sub_en, font=f_sub_en, fill=paper_fill)

        return out_img

    def render_video(
        self,
        scenes: Sequence[Tuple[float, PosterScene]],
        duration: float,
        output_mp4: str | Path,
        audio_path: Optional[str | Path] = None,
        plate_step_sec: float = 0.6,
        reveal_mode: str = "roller",
    ) -> None:
        """渲染完整 1080×1920 30fps S7 動態影片（CRF 20、最高 5 Mbps）。"""
        total_frames = int(round(duration * FPS))
        cmd = [
            "ffmpeg",
            "-y",
            "-f", "rawvideo",
            "-vcodec", "rawvideo",
            "-s", f"{W}x{H}",
            "-pix_fmt", "rgb24",
            "-r", str(FPS),
            "-i", "-",
        ]
        if audio_path:
            cmd += ["-i", str(audio_path), "-c:a", "aac", "-b:a", "192k", "-shortest"]
        cmd += [
            "-c:v", "libx264",
            "-preset", "medium",
            "-crf", "20",
            "-maxrate", "5M",
            "-bufsize", "10M",
            "-pix_fmt", "yuv420p",
            "-movflags", "+faststart",
            str(output_mp4),
        ]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        assert proc.stdin is not None
        try:
            for fi in range(total_frames):
                tt = fi / FPS
                active_start, active_scene = scenes[0]
                for st, sc in scenes:
                    if tt >= st:
                        active_start, active_scene = st, sc
                    else:
                        break
                img = self.render_frame(
                    active_scene,
                    t_local=tt - active_start,
                    frame_idx=fi,
                    plate_step_sec=plate_step_sec,
                    reveal_mode=reveal_mode,
                )
                proc.stdin.write(img.tobytes())
        finally:
            proc.stdin.close()
            ret = proc.wait()
            if ret != 0:
                raise RuntimeError(f"ffmpeg 轉檔失敗，exit code={ret}")
