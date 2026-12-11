"""S1 紙卡故事動畫｜影片紙卡共用模組（規格見 S1_紙卡故事動畫_質感規格.md 第 3.1 / 7 節）。

用途：
    把真實影片片段（例如 FX3 / Pocket 3 實拍 .mp4 或公有領域素材）
    透過 ffmpeg 裁切並抽成 30fps JPG 序列，逐格套用 S1 標準米白紙邊（PA #FBF6EE）
    與柔陰影（不快取影格），再以 easeOutBack 掉入／滑入進場貼到 1080x1920 畫布上。

最小使用範例：
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 's1-paper'))
    from video_card import VideoCard, video_credit_line

    clip = VideoCard('clips/fx3_pour.mp4', height=520, start=2.0, duration=4.5)

    def s1(t):
        lt = t - T[1]
        b = solid(NV)
        clip.place_on(b, lt, cx=540, cy=760, enter='drop', enter_start=0.1, rot=-4)
        return b
"""

from __future__ import annotations

import hashlib
import os
import shutil
import subprocess
import tempfile
from glob import glob
from typing import List, Optional, Tuple

from PIL import Image, ImageDraw, ImageFilter

from reference_b2_05_render import (
    FPS,
    PA,
    SANS,
    W,
    back,
    font,
    lerp,
    place,
    pr,
)

# 陰影層只取決於卡片外框大小與形狀，快取空白陰影底圖不快取影片格，
# 與逐格重算 GaussianBlur(22) 像素完全等價，但速度大幅提升且不佔記憶體。
_SHADOW_BASE_CACHE: dict[Tuple[int, int, bool], Image.Image] = {}


def _get_shadow_base(cw: int, ch: int, circle: bool) -> Image.Image:
    """回傳指定尺寸卡片的預算柔陰影底圖（與規格 3.1 節完全一致）。"""
    key = (cw, ch, circle)
    if key not in _SHADOW_BASE_CACHE:
        mask = Image.new("L", (cw, ch), 0)
        if circle:
            ImageDraw.Draw(mask).ellipse((0, 0, cw - 1, ch - 1), fill=255)
        else:
            mask.paste(255, (0, 0, cw, ch))
        sh = Image.new("RGBA", (cw + 120, ch + 120), (0, 0, 0, 0))
        sh.paste((0, 0, 0, 130), (60, 76), mask)
        sh = sh.filter(ImageFilter.GaussianBlur(22))
        _SHADOW_BASE_CACHE[key] = sh
    return _SHADOW_BASE_CACHE[key]


def make_pcard(
    im: Image.Image,
    h: int,
    m: int = 18,
    circle: bool = False,
    paper_col: Tuple[int, int, int] = PA,
    max_w: Optional[int] = None,
) -> Image.Image:
    """將單張 PIL.Image 包成 S1 標準紙卡（米白紙邊 m=18px ＋ 柔陰影，不快取）。

    參數：
        im: 來源影像（任意模式，內部轉為 RGB）。
        h: 卡片內照片／影片高度（px）。
        m: 米白紙邊寬度（px），預設 18。
        circle: True 時置中裁成圓形卡片；False 為長方卡片。
        paper_col: 紙邊 RGB 顏色，預設 PA (251, 246, 238)。
        max_w: 選填，長方卡內畫面最大寬度（px）；超過時等比縮小避免超出畫布。
    """
    src = im.convert("RGB")
    if circle:
        s = min(src.size)
        crop_box = (
            (src.width - s) // 2,
            (src.height - s) // 2,
            (src.width + s) // 2,
            (src.height + s) // 2,
        )
        src = src.crop(crop_box)
        if src.size != (h, h):
            src = src.resize((h, h), Image.LANCZOS)
        cw = ch = h + 2 * m
        card = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        ImageDraw.Draw(card).ellipse((0, 0, cw - 1, ch - 1), fill=paper_col + (255,))
        mk = Image.new("L", (h, h), 0)
        ImageDraw.Draw(mk).ellipse((0, 0, h - 1, h - 1), fill=255)
        card.paste(src, (m, m), mk)
    else:
        w = max(1, int(round(src.width * h / src.height)))
        target_h = h
        if max_w is not None and w > max_w:
            target_h = max(1, int(round(target_h * max_w / w)))
            w = max_w
        if src.size != (w, target_h):
            src = src.resize((w, target_h), Image.LANCZOS)
        cw, ch = w + 2 * m, target_h + 2 * m
        card = Image.new("RGBA", (cw, ch), paper_col + (255,))
        card.paste(src, (m, m))

    out = _get_shadow_base(cw, ch, circle).copy()
    out.alpha_composite(card, (60, 60))
    return out


def extract_video_frames(
    mp4_path: str,
    out_dir: Optional[str] = None,
    height: int = 540,
    start: float = 0.0,
    duration: Optional[float] = None,
    fps: int = FPS,
    max_w: Optional[int] = None,
    quality: int = 2,
    force: bool = False,
) -> List[str]:
    """用 ffmpeg 把 .mp4 片段裁切並抽成 30fps JPG 序列（%04d.jpg）。

    依規格第 7 節：
        ffmpeg -ss <起> -t <長> -i clip.mp4 -vf fps=30,scale=-2:<卡片高> f/%04d.jpg

    若指定了 max_w，則維持等比且限制寬度不超過 max_w（適合橫式 16:9 實拍素材）。
    抽幀會先寫入同層暫存資料夾再原子切換，避免多核心並行渲染時互相衝突。
    """
    mp4_abs = os.path.abspath(mp4_path)
    if not os.path.isfile(mp4_abs):
        raise FileNotFoundError(f"找不到影片檔：{mp4_abs}")

    if out_dir is None:
        st = os.stat(mp4_abs)
        sig = f"{mp4_abs}|{st.st_size}|{st.st_mtime_ns}|{height}|{start}|{duration}|{fps}|{max_w}|{quality}"
        digest = hashlib.sha1(sig.encode("utf-8")).hexdigest()[:12]
        stem = os.path.splitext(os.path.basename(mp4_abs))[0]
        cache_root = os.path.join(os.path.dirname(mp4_abs), ".s1_frames_cache")
        out_dir = os.path.join(cache_root, f"{stem}_{digest}")

    out_abs = os.path.abspath(out_dir)
    if not force and os.path.isdir(out_abs):
        existing = sorted(glob(os.path.join(out_abs, "*.jpg")))
        if existing:
            return existing

    os.makedirs(os.path.dirname(out_abs), exist_ok=True)
    tmp_dir = tempfile.mkdtemp(prefix=".extract_", dir=os.path.dirname(out_abs))
    try:
        if max_w is not None:
            # 維持原比例，同時滿足 height <= height 且 width <= max_w（偶數對齊）
            scale_expr = (
                f"scale='trunc(min({max_w},iw*{height}/ih)/2)*2'"
                f":'trunc(min({height},ih*{max_w}/iw)/2)*2'"
            )
        else:
            scale_expr = f"scale=-2:{height}"

        cmd = ["ffmpeg", "-v", "error", "-y"]
        if start and start > 0:
            cmd += ["-ss", str(start)]
        if duration is not None:
            cmd += ["-t", str(duration)]
        cmd += [
            "-i",
            mp4_abs,
            "-vf",
            f"fps={fps},{scale_expr}",
            "-q:v",
            str(quality),
            os.path.join(tmp_dir, "%04d.jpg"),
        ]
        subprocess.run(cmd, check=True)

        frames_tmp = sorted(glob(os.path.join(tmp_dir, "*.jpg")))
        if not frames_tmp:
            raise RuntimeError(f"ffmpeg 未抽出任何影格：{' '.join(cmd)}")

        if os.path.isdir(out_abs):
            if force:
                shutil.rmtree(out_abs)
                os.replace(tmp_dir, out_abs)
            else:
                # 多程序並行時另一個程序已先完成抽幀，直接沿用即可
                shutil.rmtree(tmp_dir)
        else:
            os.replace(tmp_dir, out_abs)
    except Exception:
        shutil.rmtree(tmp_dir, ignore_errors=True)
        raise

    return sorted(glob(os.path.join(out_abs, "*.jpg")))


class VideoCard:
    """S1 影片紙卡：管理單一段 .mp4（或已抽好的 JPG 序列），逐格產出紙卡並進場。"""

    def __init__(
        self,
        source: str,
        height: int = 540,
        *,
        start: float = 0.0,
        duration: Optional[float] = None,
        fps: int = FPS,
        margin: int = 18,
        circle: bool = False,
        max_w: Optional[int] = None,
        paper_col: Tuple[int, int, int] = PA,
        frames_dir: Optional[str] = None,
        force_extract: bool = False,
    ) -> None:
        self.height = height
        self.fps = fps
        self.margin = margin
        self.circle = circle
        self.max_w = max_w
        self.paper_col = paper_col

        if os.path.isdir(source):
            self.frames = sorted(glob(os.path.join(os.path.abspath(source), "*.jpg")))
            if not self.frames:
                raise FileNotFoundError(f"資料夾內沒有 .jpg 影格：{source}")
        else:
            self.frames = extract_video_frames(
                source,
                out_dir=frames_dir,
                height=height,
                start=start,
                duration=duration,
                fps=fps,
                max_w=max_w,
                force=force_extract,
            )

    @property
    def frame_count(self) -> int:
        return len(self.frames)

    @property
    def clip_duration(self) -> float:
        return len(self.frames) / float(self.fps)

    def frame_index(self, lt: float, loop: bool = False) -> int:
        """依場景時間 lt（秒）換算對應影格索引；短於口白時預設停在最後一格。"""
        n = len(self.frames)
        idx = int(max(0.0, lt) * self.fps)
        if loop:
            return idx % n
        return min(idx, n - 1)

    def frame(self, lt: float, loop: bool = False) -> Image.Image:
        """回傳時間 lt 對應的影片紙卡（RGBA，米白紙邊＋柔陰影，不快取影格）。"""
        path = self.frames[self.frame_index(lt, loop=loop)]
        with Image.open(path) as im:
            return make_pcard(
                im,
                h=self.height,
                m=self.margin,
                circle=self.circle,
                paper_col=self.paper_col,
                max_w=self.max_w,
            )

    def place_on(
        self,
        base: Image.Image,
        lt: float,
        cx: float,
        cy: float,
        *,
        enter: str = "drop",
        enter_start: float = 0.0,
        enter_dur: float = 0.5,
        rot: float = 0.0,
        sc: float = 1.0,
        al: float = 1.0,
        loop: bool = False,
        clip_offset: float = 0.0,
    ) -> None:
        """依 S1 進場曲線將影片紙卡貼上 base 畫布。

        參數：
            base: 目標 RGBA 畫布（1080x1920）。
            lt: 本場開始後的秒數（t - T[i]）。
            cx, cy: 進場完成後的卡片中心座標。
            enter: 進場方式：
                - 'drop': 從 y=-500 掉入（easeOutBack，預設）
                - 'left': 從 x=-500 滑入（easeOutBack）
                - 'right': 從 x=1580 滑入（easeOutBack）
                - 'pop': 原地縮放 0 -> sc（easeOutBack）
                - 'none': 直接顯示，無進場位移
            enter_start: 進場起點秒數（相對於 lt）。
            enter_dur: 進場時長（秒），規格預設 0.5 s。
            rot: 旋轉角度（度，建議 ±3~8°）。
            sc: 縮放倍率。
            al: 不透明度 0..1。
            loop: 片段比該句短時是否循環；False 則停在最後一格。
            clip_offset: 影片開始播放的時間偏移（秒），預設從 enter_start 開始播；
                         若想進場前就同步跑，設為 -enter_start 即可。
        """
        if lt < enter_start:
            return

        p = pr(lt, enter_start, enter_start + enter_dur) if enter_dur > 0 else 1.0
        eb = back(p)

        x, y, s = cx, cy, sc
        if enter == "drop":
            y = lerp(-500.0, cy, eb)
        elif enter == "left":
            x = lerp(-500.0, cx, eb)
        elif enter == "right":
            x = lerp(1580.0, cx, eb)
        elif enter == "pop":
            s = sc * max(0.0, eb)
        elif enter == "none":
            pass
        else:
            raise ValueError(f"不支援的 enter 模式：{enter!r}（可用 drop/left/right/pop/none）")

        play_t = max(0.0, lt - enter_start + clip_offset)
        card = self.frame(play_t, loop=loop)
        place(base, card, x, y, s, rot, al)


def video_card_frame(
    frames_dir: str,
    lt: float,
    height: int = 540,
    *,
    fps: int = FPS,
    margin: int = 18,
    circle: bool = False,
    max_w: Optional[int] = None,
    loop: bool = False,
) -> Image.Image:
    """函式版：直接從已抽好的 JPG 資料夾取第 lt 秒的影片紙卡（不快取影格）。"""
    frames = sorted(glob(os.path.join(os.path.abspath(frames_dir), "*.jpg")))
    if not frames:
        raise FileNotFoundError(f"資料夾內沒有 .jpg 影格：{frames_dir}")
    idx = int(max(0.0, lt) * fps)
    idx = (idx % len(frames)) if loop else min(idx, len(frames) - 1)
    with Image.open(frames[idx]) as im:
        return make_pcard(im, h=height, m=margin, circle=circle, max_w=max_w)


def video_credit_line(base: Image.Image, credit: str, light: bool = False) -> None:
    """在左上角 (56, 166) 繪製影片出處列（格式：影片：作者｜標題｜授權）。"""
    if not credit:
        return
    txt = credit if credit.startswith("影片：") else f"影片：{credit}"
    f = font(SANS, 22)
    draw = ImageDraw.Draw(base)
    while draw.textlength(txt, font=f) > W - 112 and len(txt) > 20:
        txt = txt[:-2]
    fill = (40, 30, 22, 210) if light else (235, 225, 205, 210)
    draw.text((56, 166), txt, font=f, fill=fill)
