# motion-fx：影片動態質感模組（2026-11-30 起）

Jim 11/30 拍板：**新做的影片一律加這層動態**；已經排好的庫存照常發、不重做。
風格參考 SunUI（sunui.synvize.com，「少一點發光、多一點細節」），用純 HTML/CSS/JS 自己重寫，不引用它的程式碼。

## 做法
1. 照平常流程出好 Reel（配音、配樂、字幕、標題都不變）。
2. 用 faster-whisper 抓口白時間，挑 **3–6 個關鍵時刻**（數字、清單、前後對比、金句、重要照片）。
3. 寫 `spec.json`，先 `--preview` 看靜態圖，再正式渲染：
   ```
   python3 tools/motion-fx/render.py spec.json --preview prev.jpg
   python3 tools/motion-fx/render.py spec.json --base 原片.mp4 --out 新片.mp4
   ```
   只蓋 spec 指定的區域與時段，其他時間原片照常顯示。60 秒片約 2–3 分鐘渲染完。
4. 同檔名放進 `social/media/<頻道>/`，排程不用改。

## 六種動態（type）
| type | 用在 | 必填 |
|---|---|---|
| counter | 價格、年份、數量 | prefix／value／suffix、label、kicker、img（可選，圓形照片底） |
| grid | 「100 張」「20 種」這種數量 | n、cols、unit、sub、img |
| stack | 以前有多麻煩、一步一步疊上去 | tags[{html,at,until}]、sub、count、sweep |
| photo | 重要照片登場（模糊轉清楚＋明體大字） | img、title、pos、color |
| compare | 前後／新舊對比（滑桿自己拉一次） | left、right、leftLabel、rightLabel、title |
| quote | 廣告詞、名言、結論 | lines[]、sub、img、size |

各頻道換 `accent`（品牌色）與 `bg`；區域用 `x/y/width/height`（相機控是中間 1080×1080，y=420）。

## 規則
- 一支片動態段落不超過一半時間，留原本的照片運鏡呼吸。
- compare 只用在真的「同一件事前後不同」的兩張圖，不要硬湊。
- 字要對口白；畫面上的大字是口白重點的縮寫，不要跟字幕一字不差。
- 範例：`examples/camerakong_a02/spec.json`（相機控 A02 柯達，第一支套用的影片）。
