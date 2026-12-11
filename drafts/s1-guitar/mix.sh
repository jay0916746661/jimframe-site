#!/bin/bash
# mix.sh 46 標題 → 配樂版＝人聲＋原配樂床＋音效×0.55、音效版＝人聲＋音效×0.8，都 -14 LUFS
e=$1; name=$2; G=/home/claude/g3/out; O=/home/claude/s1g/out
ffmpeg -v error -y -i $G/ep${e}_voice.wav -i $G/ep${e}_bed.wav -i $O/sfx_$e.wav -filter_complex "[0:a]aformat=channel_layouts=stereo[v];[2:a]volume=0.55[s];[v][1:a][s]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-2.0:LRA=11[a]" -map "[a]" -ar 48000 $O/a${e}A.wav
ffmpeg -v error -y -i $G/ep${e}_voice.wav -i $O/sfx_$e.wav -filter_complex "[0:a]aformat=channel_layouts=stereo[v];[1:a]volume=0.8[s];[v][s]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-2.0:LRA=11[a]" -map "[a]" -ar 48000 $O/a${e}B.wav
for t in A B; do
  I=$(ffmpeg -hide_banner -i $O/a${e}$t.wav -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print $2}')
  g=$(python3 -c "print(-14-($I)+0.5)"); ffmpeg -v error -y -i $O/a${e}$t.wav -af "volume=${g}dB,alimiter=limit=0.84:level=false" -ar 48000 $O/g${e}$t.wav && mv $O/g${e}$t.wav $O/a${e}$t.wav
  lab=$([ $t = A ] && echo 配樂版 || echo 音效版)
  ffmpeg -v error -y -i $O/ep${e}_s1.mp4 -i $O/a${e}$t.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$O/六弦101_EP${e}_${name}_S1_${lab}.mp4"
done
rm -f $O/a${e}A.wav $O/a${e}B.wav
for t in 配樂版 音效版; do ffmpeg -hide_banner -i "$O/六弦101_EP${e}_${name}_S1_${t}.mp4" -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1; done
ls -la $O/六弦101_EP${e}_*
