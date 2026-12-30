#!/bin/bash
# 一集全流程：render_ep.sh <頻道> <EP> <人聲44.1k wav> <工作目錄> <成品資料夾>
# 例：render_ep.sh 咖啡101 EP174 /tmp/w/c174.wav /tmp/w /repo/render-outputs/20261205
set -e
ch=$1; ep=$2; wav=$3; W=$4; O=$5; n=${ch}_${ep}; H=$(cd "$(dirname "$0")" && pwd)
rm -rf "$W/$n/f"; for k in 0 1 2 3; do node "$H/shot.js" "$n" frames "$W/$n" $k 4 > "$W/$n.log$k" 2>&1 & done; wait
grep -h "errs" "$W/$n".log* | grep -v 'errs \[\]' && { echo "渲染錯誤 $n"; exit 1; }
python3 "$H/audio_one.py" "$n" "$wav" "$W/$n/aud" 2>/dev/null
mkdir -p "$O/$ch" "$W/sfxver/$ch"
for v in music:"$O/$ch/$ep.mp4" sfx:"$W/sfxver/$ch/${ep}_人聲音效版.mp4"; do a=${v%%:*}; out=${v#*:}
 ffmpeg -nostdin -y -v error -framerate 30 -i "$W/$n/f/f%04d.jpg" -i "$W/$n/aud/$a.wav" -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -shortest -movflags +faststart "$out"; done
echo "$n $(ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,width,height,r_frame_rate -of csv=p=0 "$O/$ch/$ep.mp4") $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$O/$ch/$ep.mp4") wav=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$wav")"
rm -rf "$W/$n/f"
