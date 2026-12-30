"""一鍵產出 T041 三支快門速度試驗 Reel（S0 / S1 / S2）與各 4 張縮圖，存到 Google Drive T041 資料夾。

用法：
  python3 tools/video-styles/jimframe/build_all.py
  python3 tools/video-styles/jimframe/build_all.py --styles s0 s1 s2 --out-dir "/path/to/T041"
"""
import argparse
import json
import os
import shutil
import subprocess
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from common import extract_thumbnails
from render_s0 import render_s0
from render_s1 import render_s1
from render_s2 import render_s2

DEFAULT_DRIVE_DIR = os.path.expanduser(
    "~/Library/CloudStorage/GoogleDrive-jay0916746661@gmail.com/"
    "我的雲端硬碟/AI 共同大腦/20_Gemini交件/antigravity/T041"
)
TMP_DIR = "/tmp/t041_build"

RENDERERS = {
    "s0": ("jimframe-shutter-s0", render_s0),
    "s1": ("jimframe-shutter-s1", render_s1),
    "s2": ("jimframe-shutter-s2", render_s2),
}


def probe_video(mp4_path):
    res = subprocess.run(
        [
            "ffprobe", "-v", "error", "-print_format", "json",
            "-show_format", "-show_streams", mp4_path,
        ],
        capture_output=True, text=True, check=True,
    )
    info = json.loads(res.stdout)
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    size_mb = os.path.getsize(mp4_path) / (1024 * 1024)
    return {
        "width": int(v["width"]),
        "height": int(v["height"]),
        "fps": v["r_frame_rate"],
        "duration": round(float(info["format"]["duration"]), 2),
        "size_mb": round(size_mb, 2),
        "has_audio": a is not None,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--styles", nargs="+", default=["s0", "s1", "s2"], choices=["s0", "s1", "s2"])
    ap.add_argument("--out-dir", default=DEFAULT_DRIVE_DIR)
    args = ap.parse_args()

    os.makedirs(TMP_DIR, exist_ok=True)
    os.makedirs(args.out_dir, exist_ok=True)

    summary = {}
    for st in args.styles:
        name, fn = RENDERERS[st]
        tmp_mp4 = os.path.join(TMP_DIR, f"{name}.mp4")
        tmp_wav = os.path.join(TMP_DIR, f"{name}.wav")
        fn(tmp_mp4, tmp_wav)

        # 抽第 1, 5, 10, 15 秒縮圖
        thumbs = extract_thumbnails(tmp_mp4, TMP_DIR, name, times=(1, 5, 10, 15))
        meta = probe_video(tmp_mp4)
        print(f"  [檢查] {name}.mp4 -> {meta}")

        # 複製到 Google Drive 同步資料夾
        dst_mp4 = os.path.join(args.out_dir, f"{name}.mp4")
        shutil.copy2(tmp_mp4, dst_mp4)
        for th in thumbs:
            shutil.copy2(th, os.path.join(args.out_dir, os.path.basename(th)))
        summary[name] = meta

    print("\n=== T041 全部產出完成 ===")
    print("輸出資料夾：", args.out_dir)
    for k, v in summary.items():
        print(f"  - {k}.mp4: {v['width']}x{v['height']}, {v['duration']}s, {v['size_mb']} MB, audio={v['has_audio']}")


if __name__ == "__main__":
    main()
