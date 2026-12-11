# S1 紙卡故事動畫：雙人舞試驗片參考實作

這是 Claude 在 2026-12-08 為 socialdance101 的 `b2_05_savoy-battle-1937`（Savoy 樂團大戰）做的一次性試驗片。**這是範例，不是正式模板**，T039 要把它整理成可重用的模板。

## 檔案
- `reference_b2_05_render.py`：PIL 逐格繪製 1080×1920、30fps。每句一個場景函式（s0–s9），轉場是圓形擴散，字幕與頂欄最後才疊。用法：`python3 reference_b2_05_render.py <起始格> <結束格> <輸出.raw>`，兩段並行後用 ffmpeg 串。
- `video_card.py`：**影片紙卡共用模組**（S1 質感規格第 7 節）。支援輸入 `.mp4` 片段（FX3 / Pocket 3 實拍或公有領域影片），自動用 ffmpeg 抽 30fps JPG 序列，逐格即時套用米白紙邊（`PA #FBF6EE`，`m=18px`）與柔陰影（不快取影格），並用 `easeOutBack` 掉入／滑入進場貼到畫布上。
- `reference_sfx.py`：用 numpy 合成音效（whoosh、thud、pop、tick、snare、clap），依場景起點排時間。
- `ref_photos/bg.jpg`：Benny Goodman 1942，James J. Kriegsmann，公有領域（Wikimedia Commons「Benny Goodman 1942.jpg」）。
- `ref_photos/sv.jpg`：1936 年 Life 刊出的 Savoy 舞池照，作者不詳，公有領域（Wikimedia Commons「Dancing at the Savoy Ballroom 1936.jpg」）。

## 影片紙卡快速用法（`video_card.py`）
```python
from video_card import VideoCard, video_credit_line

# 1. 建立影片紙卡（會自動呼叫 ffmpeg 裁切並抽成 30fps JPG 序列，同參數會重用不重抽）
clip = VideoCard('clips/fx3_shot.mp4', height=520, start=1.5, duration=4.0, max_w=860)

# 2. 在場景函式裡逐格貼上（支援 drop / left / right / pop / none 進場；loop=False 播完停末格）
def s1(t):
    lt = t - T[1]
    b = solid(NV)
    clip.place_on(b, lt, cx=540, cy=760, enter='drop', enter_start=0.1, enter_dur=0.5, rot=-4, loop=False)
    video_credit_line(b, 'Jim Lin｜實拍素材｜自攝', light=False)
    return b
```

## 這支片的風格身分證（S1）
平塗色底每場換色（橘 #ff7a1a、藏青 #14213d、藍綠 #0f8b8d、珊瑚紅 #e8472f、墨黑 #16161a、紫 #5b2a86）＋唱片圓圈＋紙卡主物件（掉入、旋轉、回彈）＋大字年份與數字滾動＋蓋章＋中英雙語字幕（重點字金色）＋每 1 到 1.5 秒一個動作。不使用紙張紋理、剪報、膠帶（那是 S2）。

## 配音與時間
沿用原片聲音（`ffmpeg -i 原片.mp4 -vn -ac 1 -ar 48000 voice.wav`），每句起點用 `video-style-library/scripts/line_times.py` 從舊片字幕偵測：`T=[0.0,2.8,6.3,8.3,10.7,12.7,14.9,17.3,19.9,21.9]`，總長 25.5 秒。音效混 0.55 倍、`loudnorm=I=-14:TP=-2.0:LRA=11`（TP 設 `-2.0` 讓 AAC 編碼後真峰值穩壓在 `-1.5 dBTP` 以下）。

## 試驗片位置
成品由 Jim 在對話中收到（`sd101_trial_b2_05_S1_photos.mp4`）；不 commit mp4。
