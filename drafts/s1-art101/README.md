# 藝術101 S1 紙卡版製作包（@art101.tw）

風格：video-style-library 的 S1（紙卡故事動畫），一集只用 S1。第一集：mh32 霍爾班《大使》（2026-12-09）。

## 頻道視覺（定版）
- **配色（每句換一個底色）**：靛藍 `#1B2556`、米白 `#EFE4CC`、墨黑 `#121214`、朱紅 `#A8281E`、苔綠 `#1F3B2D`；金箔 `#D6AC68` 當強調色（書寫體、圈選、粒子）。
- **背景粒子**：金色顏料粉塵＋短筆觸，全片慢慢往上飄（`pigment_bg`）。
- **名畫用金框紙卡**（`frame_card`），其他照片用白邊紙卡（`pcard`）。
- **示意圖**（自己畫，不用 logo、不用 AI 圖）：
  - 放大鏡看局部 `loupe`
  - 視線／箭頭圖 `arrow`（可虛線）、眼睛 `icon_eye`
  - 年份卡 `year_card`、年份滾動數字
  - 器物小圖示 `icon_globe`（天球儀／地球儀）、`icon_lute`、`icon_book`
  - A vs B 二選一 `vs_cards`（結尾提問）、印章 `stamp`
- **頂欄**：`● 集名｜藝術101`。左上角出處：`作者｜標題｜授權｜Wikimedia Commons`。

## 檔案
- `art101_common.py`：共用（配色、粒子、紙卡、示意圖、字幕換行、render）。依賴 `../s1-paper/reference_b2_05_render.py` 與 `../s1-bubbletea/fonts/`。
- `mh32.py`：一集一個檔，寫 `SC`、`T`、`DUR`、`CRED`、`TITLE`、`LIGHT`，最後 `run(globals())`。
- `sfx_mh32.py`：照 video-style-library `scripts/sfx_synth.py` 改的音效軌（whoosh、pop、thud、圈選筆刷聲）。
- `ph/`：這集用到的圖（Commons 標準縮圖；`skull.jpg` 是程式壓回的示意）。

## 步驟（照 drafts/s1-bubbletea/README.md）
1. 劇本：`tools/reel-render/episodes/art101/art101_mhNN.json`；配音沿用 GitHub reel-render 成品（v1＝配音配樂版、v3＝只有人聲版）。
2. 對時：`ffmpeg -i v3.mp4 -af silencedetect=noise=-35dB:d=0.25 -f null -`，每句起點＝靜音結束點；句中停頓要對照字幕跳過。
3. 照片：只用 Wikimedia Commons（可走 `commons-fetch.yml`，spec 放 `tools/commons-fetch/`），每集至少 5 張。
4. 縮圖：`python3 mhNN.py thumbs 1,4,...(16 個秒數) sheet.jpg`，確認卡片不壓字幕（y≈1380 以下）。
5. 分兩段渲染：`python3 mhNN.py 0 690 /dev/stdout | ffmpeg -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - ...`
6. 混音：配樂版＝v1 音軌＋音效 ×0.55；音效版＝v3 人聲＋音效 ×0.8；都 `loudnorm=I=-14`。
7. 換進佇列：同檔名覆蓋 `social/media/art101/mh/mhNN.mp4`（配樂版）與 `covers/mhNN.jpg`（1.2 秒那格），佇列不用改。

## 第二批（2026-12-09）：mh33 美國哥德式、mh36 梅杜莎之筏、mh40 名畫實際尺寸
- 都當試驗片發（正片後 20／40 分鐘），正片不動。
- 新示意圖（在 `art101_common.py` 後段）：`person_icon` 人形比例尺、`size_rect` 尺寸框、`dots_grid` 人數點陣、`window_icon` 哥德式尖窗、`ship_icon`、`raft_icon` 木筏模型、`easel_icon` 畫架、`num_roll` 數字滾動。
- 還有版權的畫（達利《記憶的堅持》、畢卡索《格爾尼卡》）只畫尺寸框，不放畫面。
- 音效：`sfx_generic.py '{"T":[...],"dur":秒數,"thud":[...],"out":"sfx.wav"}'`，換句 whoosh、每 1.15 秒一個 pop。
