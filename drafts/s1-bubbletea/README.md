# 手搖飲的身世｜S1 紙卡版製作包（2026-12-09 Jim 定版）

Jim 看過 `bt_a01` 珍奶 S1 版後說「這個版本非常好」，這個頻道之後的 Reel 一律照這個做法。
風格規則見 video-style-library 技能 `styles/01-paper-card-story.md`（S1），一集只用 S1，不混別的風格。

## 檔案
| 檔 | 用途 |
|---|---|
| `bt_common.py` | a02 起的共用：示意圖（地圖小卡、泡沫杯、雪克杯、搖茶機、路邊攤、雜誌、長條圖）、字幕數字不拆行、通用 render；新集數 `from bt_common import *` |
| `a02.py`、`b01.py` | 泡沫紅茶、50嵐 S1 版（檔頭寫出處） |
| `sfx_bt.py` | a02／b01 合成音效：`python3 sfx_bt.py a02` |
| `a01.py` | 珍奶誰發明的（bt_a01）的 S1 渲染程式，新集數複製一份改場景 |
| `sfx_a01.py` | 這集的合成音效（時間點跟著 `T` 改） |
| `ph/` | 這集用的 Wikimedia Commons 照片（作者、授權寫在 `a01.py` 的 `CRED`） |
| `fonts/` | Great Vibes（書寫體）、Cormorant Garamond Italic（OFL 授權） |
| 依賴 | `../s1-paper/reference_b2_05_render.py`（共用的紙卡、印章、字幕、轉場函式） |

## 這個頻道的視覺規則（定版）
- 配色：奶茶棕 `#4A2E1F`、米白 `#EFE4CC`、茶色 `#C8783A`、靛藍 `#1B2556`、紅 `#A8281E`、墨 `#121214`、金 `#F0B35A`；每句換一個底色
- 背景：全片有珍珠圓點慢慢飄（`pearls_bg`）
- 每 1–1.5 秒一個動作：照片紙卡落下／滑入、年份滾動、膠囊標籤、手繪圈、紅筆劃掉、蓋章、書寫體英文副標
- **每集至少 5 張真實照片＋3 種自己畫的示意圖**（台灣地圖定位、杯子示意、劃掉、蓋章、地球）
- 照片只用 Wikimedia Commons（看授權）或自己拍的；出現時左上角標「照片：作者｜標題｜授權｜Wikimedia Commons」；不用店家 logo、不用 AI 生成圖
- 有爭議的說法畫成「A vs B」兩張卡，不下結論

## 做一集的步驟
1. 劇本：`tools/reel-render/episodes/bubbletea/<id>_tech.json`（每句都要有出處）
2. 配音：先用 GitHub `reel-render.yml`（engine=tech）出一版，取它的配音（v1＝配音配樂、v3＝只有人聲）
3. 對時：`python3 <技能>/scripts/line_times.py <reel.mp4>` 得到每句起點 → 填進 `T`、`DUR`
4. 找照片：Chrome 開 commons.wikimedia.org 用 API 搜（容器直連常被擋），縮圖用標準寬 1280／960／500 下載到 `ph/`
5. 複製 `a01.py` 改 8 個場景函式 → `python3 <ep>.py thumbs 0.8,2.2,... sheet.jpg` 先看縮圖 → 兩個行程分段渲染 → ffmpeg 合成
6. 聲音：配樂版＝原 v1 音軌＋音效 ×0.55；音效版＝v3 人聲＋音效 ×0.8；都 `loudnorm I=-14`
7. 成片放 `social/media/bubbletea.origins/<id>_reel.mp4`，佇列帳號填 `bubbletea.origins`

## 已完成
- bt_a01 珍奶誰發明的：S1 配樂版已換進佇列（12/10 20:00）
- bt_a02 泡沫紅茶（12/12 20:00）、bt_b01 50嵐（12/14 20:00）：12/9 晚改成 S1 配樂版換進佇列（同檔名覆蓋）
- 配音沿用 GitHub reel-render 的 artifact（配音配樂版＝v1、只有人聲版＝v3），對時用 v3 的停頓（silencedetect），不是 line_times.py
- 容器直連 Commons API 常 429：用 Chrome 開 API 網址讀 JSON，再用 upload.wikimedia.org 標準寬度縮圖下載
