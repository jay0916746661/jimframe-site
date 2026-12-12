"""產出【雙北週末地圖 EP01 淡水站】S7 復古海報 3 張挑色靜態海報 + 0.6 秒色版轉場驗證圖。

用法：
  python3 render_tamsui_pick3.py
  python3 render_tamsui_pick3.py --out-dir /path/to/preview
"""

from __future__ import annotations

import argparse
from pathlib import Path
from PIL import Image

from s7_poster import HERE, PALETTES, PosterScene, S7PosterRenderer

DEFAULT_OUT = Path.home() / (
    "Library/CloudStorage/GoogleDrive-jay0916746661@gmail.com/"
    "我的雲端硬碟/AI 共同大腦/20_Gemini交件/antigravity/s7-poster/preview"
)

TAMSUI_SCENE = PosterScene(
    channel_zh="雙北週末地圖",
    channel_en="WEEKEND MAP",
    issue_tag="EP01 · TAMSUI",
    en_banner="TAMSUI STATION",
    zh_title="淡水站",
    zh_subtitle="從 1901 鐵道終點，走進紅磚拱廊與淡水河岸",
    photo_path=str(HERE / "assets" / "tamsui_station.jpg"),
    photo_credit="照片：Cheng-en Cheng｜MRT Tamsui Station 20070709｜CC BY-SA 2.0｜Wikimedia Commons",
    info_left="R28 · 1901",
    info_center="新北淡水 · 紅磚飛簷車站",
    info_right="NEW TAIPEI",
    sub_zh="走出淡水捷運站，其實你踩在百年鐵道終點上。",
    sub_en="Step out of Tamsui Station—you are standing on a century-old rail terminus.",
    focus_x=0.18,
    focus_y=0.45,
    show_sun_deco=True,
)

FILENAMES = {
    "A": "S7_A_riso_pink_blue_tamsui.png",
    "B": "S7_B_vintage_green_mustard_brick_tamsui.png",
    "C": "S7_C_navy_orange_cream_tamsui.png",
}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--transition-check", action="store_true", help="同時輸出 0.6s 逐層印上來轉場 4 格驗證圖")
    args = parser.parse_args()

    out_dir: Path = args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    for key in ("A", "B", "C"):
        renderer = S7PosterRenderer(palette_key=key)
        # t_local=3.0s 確保所有色版已完成 0.6s 逐層印製並展開字距
        img = renderer.render_frame(TAMSUI_SCENE, t_local=3.0, frame_idx=0, plate_step_sec=0.6)
        out_path = out_dir / FILENAMES[key]
        img.save(out_path, format="PNG")
        print(f"OK [{key}] {PALETTES[key].label} -> {out_path} ({img.size[0]}x{img.size[1]}, {out_path.stat().st_size // 1024} KB)")

    if args.transition_check:
        renderer_b = S7PosterRenderer(palette_key="B")
        times = [0.35, 0.95, 1.55, 2.10]
        thumbs = [
            renderer_b.render_frame(TAMSUI_SCENE, t_local=t, frame_idx=int(t * 30), plate_step_sec=0.6).resize(
                (360, 640), Image.Resampling.LANCZOS
            )
            for t in times
        ]
        sheet = Image.new("RGB", (360 * len(thumbs), 640), (242, 232, 213))
        for i, th in enumerate(thumbs):
            sheet.paste(th, (i * 360, 0))
        sheet_path = out_dir / "S7_transition_06s_check.png"
        sheet.save(sheet_path, format="PNG")
        print(f"OK [transition] -> {sheet_path}")


if __name__ == "__main__":
    main()
