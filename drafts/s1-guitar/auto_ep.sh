#!/bin/bash
# auto_ep.sh 48 → S1 兩版＋換進 js2（不 commit）
e=$1; cd /home/claude/s1g; mkdir -p out
name=$(python3 -c "import json;print(json.load(open('/home/claude/g3/scripts/ep$e.json'))['title'].replace(' ','').replace('/','／'))")
python3 auto.py $e sfx >/dev/null && python3 sfx_gs.py $e >/dev/null || { echo FAIL sfx $e; exit 1; }
N=$(python3 -c "import json,math;print(math.ceil(json.load(open('/home/claude/g3/out/ep${e}_s1timing.json'))['dur']*30))"); h=$((N/2))
enc(){ ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -preset veryfast -crf 20 -maxrate 5M -bufsize 10M -pix_fmt yuv420p "$1"; }
python3 auto.py $e 0 $h /dev/stdout | enc out/s${e}a.mp4 &
python3 auto.py $e $h $N /dev/stdout | enc out/s${e}b.mp4; wait
printf "file 's${e}a.mp4'\nfile 's${e}b.mp4'\n" > out/l$e.txt
ffmpeg -v error -y -f concat -safe 0 -i out/l$e.txt -c copy out/ep${e}_s1.mp4 || { echo FAIL render $e; exit 1; }
rm -f out/s${e}a.mp4 out/s${e}b.mp4 out/l$e.txt
./mix.sh $e "$name" > /dev/null
rm -f /home/claude/g3/out/六弦101_EP${e}_*_配音配樂版.mp4 /home/claude/g3/out/六弦101_EP${e}_*_人聲音效版.mp4
rm -f out/ep${e}_s1.mp4 out/sfx_$e.wav /home/claude/g3/out/ep${e}_voice.wav /home/claude/g3/out/ep${e}_bed.wav
L=$(for t in 配樂版 音效版; do ffmpeg -hide_banner -i "out/六弦101_EP${e}_${name}_S1_${t}.mp4" -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print $2}'; done | tr '\n' ' ')
echo "ok $e $name LUFS $L"
