#!/bin/bash
set -euo pipefail
# 咖啡101 EP173 蛋咖啡 S1 紙卡版一條龍渲染腳本
# 產出：兩版 mp4（配音配樂版、人聲音效版，-14 LUFS）、16 格縮圖總表、3 張與 T034 並排對照圖

HERE="$(cd "$(dirname "$0")" && pwd)"
WORK="${WORK:-$HOME/render-coffee-jazz/work/s1_coffee_EP173}"
DRIVE_OUT="${DRIVE_OUT:-$HOME/Library/CloudStorage/GoogleDrive-jay0916746661@gmail.com/我的雲端硬碟/AI 共同大腦/20_Gemini交件/antigravity/T043}"
VOICE_MP3="${VOICE_MP3:-$HOME/render-coffee-jazz/in/咖啡101/EP173.mp3}"
T034_MUSIC_WAV="${T034_MUSIC_WAV:-$HOME/render-coffee-jazz/work/coffee_EP173/e_music.wav}"
T034_VIDEO="${T034_VIDEO:-$HOME/render-coffee-jazz/out/咖啡101/咖啡101_EP173_蛋咖啡_配音配樂版.mp4}"

mkdir -p "$WORK" "$DRIVE_OUT"

# 1. 產出 16 格縮圖總表（涵蓋全部 11 場）
echo "[1/5] 產出 16 格縮圖總表..."
python3 "$HERE/ep173.py" thumbs \
  "2.9,5.0,8.5,12.2,16.5,19.1,21.5,24.3,26.8,32.5,35.6,37.8,40.3,42.8,46.8,54.5" \
  "$DRIVE_OUT/咖啡101_EP173_蛋咖啡_S1_16格縮圖總表.png"

# 2. 合成音效
echo "[2/5] 合成 S1 音效..."
python3 "$HERE/sfx_cf.py" "$WORK/sfx_173.wav"

# 3. 4 行程平行渲染 1670 格（55.66s @ 30fps）
echo "[3/5] 4 行程平行渲染無聲視訊（1080x1920 30fps）..."
TOTAL=1670
Q1=418; Q2=835; Q3=1253

render_part() {
  local idx=$1 a=$2 b=$3
  python3 "$HERE/ep173.py" "$a" "$b" - | \
    ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - \
      -c:v libx264 -preset medium -crf 20 -maxrate 5M -bufsize 10M -pix_fmt yuv420p \
      "$WORK/part_${idx}.mp4"
}

render_part 1 0 "$Q1" &
render_part 2 "$Q1" "$Q2" &
render_part 3 "$Q2" "$Q3" &
render_part 4 "$Q3" "$TOTAL" &
wait

printf "file '%s'\n" "$WORK/part_1.mp4" "$WORK/part_2.mp4" "$WORK/part_3.mp4" "$WORK/part_4.mp4" > "$WORK/concat.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$WORK/concat.txt" -c copy "$WORK/video_only.mp4"

# 4. 混音兩版（-14 LUFS）
echo "[4/5] 混音兩版並校正至 -14 LUFS..."
# A: 配音配樂版（沿用 T034 e_music.wav 原配音+原配樂床，疊加 S1 音效 x0.42）
ffmpeg -v error -y -i "$T034_MUSIC_WAV" -i "$WORK/sfx_173.wav" \
  -filter_complex "[0:a]aresample=48000,aformat=channel_layouts=stereo[m];[1:a]volume=0.42[s];[m][s]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" \
  -map "[a]" -ar 48000 "$WORK/mix_A.wav"

# B: 人聲音效版（純原配音 EP173.mp3 補齊至 55.66s + S1 音效 x0.75）
ffmpeg -v error -y -i "$VOICE_MP3" -i "$WORK/sfx_173.wav" \
  -filter_complex "[0:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur=55.66[v];[1:a]volume=0.75[s];[v][s]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" \
  -map "[a]" -ar 48000 "$WORK/mix_B.wav"

for tag in A B; do
  I_VAL=$(ffmpeg -hide_banner -i "$WORK/mix_${tag}.wav" -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print $2}')
  GAIN=$(python3 -c "print(round(-14.0 - ($I_VAL), 2))")
  ffmpeg -v error -y -i "$WORK/mix_${tag}.wav" -af "volume=${GAIN}dB,alimiter=limit=0.84:level=false" -ar 48000 "$WORK/norm_${tag}.wav"
  if [ "$tag" = "A" ]; then
    OUT_MP4="$DRIVE_OUT/咖啡101_EP173_蛋咖啡_S1_配音配樂版.mp4"
  else
    OUT_MP4="$DRIVE_OUT/咖啡101_EP173_蛋咖啡_S1_人聲音效版.mp4"
  fi
  ffmpeg -v error -y -i "$WORK/video_only.mp4" -i "$WORK/norm_${tag}.wav" \
    -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT_MP4"
done

# 5. 與 T034 奶油色版並排截 3 張對照圖（開頭 2.9s、中段 26.8s、結尾 54.5s）
echo "[5/5] 產出 3 張 T034 vs S1 並排對照圖..."
python3 - "$T034_VIDEO" "$DRIVE_OUT/咖啡101_EP173_蛋咖啡_S1_配音配樂版.mp4" "$DRIVE_OUT" "$WORK" <<'PYEOF'
import sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont

t034_v, s1_v, out_dir, work = sys.argv[1:5]
font_path = os.path.expanduser('~/Library/Fonts/NotoSansCJKtc-Bold.otf')
f = ImageFont.truetype(font_path, 40)

shots = [
    ('01_開頭', 2.9),
    ('02_中段', 26.8),
    ('03_結尾', 54.5),
]
for label, ts in shots:
    p_left = os.path.join(work, f'cmp_left_{label}.png')
    p_right = os.path.join(work, f'cmp_right_{label}.png')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ts), '-i', t034_v, '-frames:v', '1', p_left], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ts), '-i', s1_v, '-frames:v', '1', p_right], check=True)
    imL = Image.open(p_left).convert('RGB').resize((720, 1280), Image.LANCZOS)
    imR = Image.open(p_right).convert('RGB').resize((720, 1280), Image.LANCZOS)
    gap = 28
    hdr = 86
    canvas = Image.new('RGB', (720 * 2 + gap * 3, 1280 + hdr + gap), (26, 18, 14))
    d = ImageDraw.Draw(canvas)
    d.text((gap + 360, hdr // 2), f'T034 奶油色版（{ts:.1f}s）', font=f, fill=(242, 232, 214), anchor='mm')
    d.text((gap * 2 + 720 + 360, hdr // 2), f'T043 S1 紙卡版（{ts:.1f}s）', font=f, fill=(242, 188, 66), anchor='mm')
    canvas.paste(imL, (gap, hdr))
    canvas.paste(imR, (gap * 2 + 720, hdr))
    out_p = os.path.join(out_dir, f'對照圖_{label}_T034_vs_S1.png')
    canvas.save(out_p)
    print('saved compare ->', out_p)
PYEOF

echo "=== 驗證輸出規格 ==="
for f in "$DRIVE_OUT/咖啡101_EP173_蛋咖啡_S1_配音配樂版.mp4" "$DRIVE_OUT/咖啡101_EP173_蛋咖啡_S1_人聲音效版.mp4"; do
  echo "--- $(basename "$f") ---"
  ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate -show_entries format=duration,size -of default=nw=1 "$f"
  ffmpeg -hide_banner -i "$f" -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1
done
ls -lh "$DRIVE_OUT"
