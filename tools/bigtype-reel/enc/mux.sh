# mux.sh 畫面 配樂版聲音 人聲音效版聲音 成品前綴 [位元率k]
R=${5:-3500}; ffmpeg -y -v error -i "$1" -i "$2" -map 0:v -map 1:a -c:v libx264 -preset medium -crf 20 -maxrate ${R}k -bufsize $((R*2))k -pix_fmt yuv420p -c:a aac -b:a 320k -ar 48000 -shortest -movflags +faststart "$4_配音配樂版.mp4"
ffmpeg -y -v error -i "$4_配音配樂版.mp4" -i "$3" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -shortest -movflags +faststart "$4_人聲音效版.mp4"; ls -la "$4"* | awk '{print $5/1e6" MB",$NF}'
