"""從既有 Reel 的字幕變化偵測每句起點（沿用原配音時用）。
用法: python3 line_times.py <video.mp4> [字幕區 y 起點=1380] [高度=320]
輸出: 每句字幕換行的秒數清單（第一個約為 0）。結尾補上影片長度即為 T 陣列。
"""
import subprocess, sys
import numpy as np

src = sys.argv[1]
y0 = int(sys.argv[2]) if len(sys.argv) > 2 else 1380
hh = int(sys.argv[3]) if len(sys.argv) > 3 else 320
p = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vf',
                    f'fps=10,crop=1080:{hh}:0:{y0},scale=270:{hh // 4},format=gray',
                    '-f', 'rawvideo', '-'], capture_output=True).stdout
f = np.frombuffer(p, np.uint8).reshape(-1, hh // 4, 270).astype(float)
m = f > 170  # 白字
d = np.array([(m[i] ^ m[i - 2]).mean() for i in range(2, len(m))])
t = np.arange(2, len(m)) / 10
pk = []
for i in range(1, len(d) - 1):
    if d[i] > 0.01 and d[i] >= d[i - 1] and d[i] >= d[i + 1] and (not pk or t[i] - pk[-1] > 1.5):
        pk.append(round(float(t[i]) - 0.1, 1))
print(pk)
