#!/bin/bash
e=$1; cd /home/claude/s1g; mkdir -p out
N=$(python3 -c "import json,math;print(math.ceil(json.load(open('/home/claude/g3/out/ep${e}_s1timing.json'))['dur']*30))"); h=$((N/2))
enc(){ ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -preset veryfast -crf 20 -maxrate 5M -bufsize 10M -pix_fmt yuv420p "$1"; }
python3 ep$e.py 0 $h /dev/stdout | enc out/s${e}a.mp4 &
python3 ep$e.py $h $N /dev/stdout | enc out/s${e}b.mp4; wait
printf "file 's${e}a.mp4'\nfile 's${e}b.mp4'\n" > out/l$e.txt
ffmpeg -v error -y -f concat -safe 0 -i out/l$e.txt -c copy out/ep${e}_s1.mp4 && rm -f out/s${e}a.mp4 out/s${e}b.mp4 out/l$e.txt; echo done $e $N
