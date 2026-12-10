# 爵士101｜S1 紙卡版製作包（2026-12-09 第一集試做：EP59）

風格規則：video-style-library 技能 `styles/01-paper-card-story.md`（S1），一集只用 S1。做法照 `../s1-bubbletea/README.md`。

## 這個頻道的視覺
- 配色：午夜藍 `#141E3A`、銅金 `#E5A93B`、米白 `#EFE4CC`、磚紅 `#B23A28`、墨 `#121214`、藍綠 `#166E78`、銅棕 `#8C6028`；每句換一個底色
- 背景：全片金色音符 ♪♫ 慢慢往上飄（`notes_bg`）
- 示意圖（`jz_common.py`）：小號側面＋喇叭口吸盤開合（`trumpet_icon`）、馬桶吸盤拆木柄（`plunger_icon`）、聲音波形悶住→打開（`wave_icon`）、店面小卡（`shop_card`）、箭頭、年份滾動
- 頂欄：● 集名｜爵士101；照片左上標「作者｜標題｜授權｜Wikimedia Commons」

## 檔案
| 檔 | 用途 |
|---|---|
| `jz_common.py` | 共用：配色、音符背景、照片紙卡、膠囊、示意圖、字幕數字不拆行、render |
| `ep59.py` | EP59 馬桶吸盤弱音器（10 場、45.8 秒），檔頭寫出處 |
| `sfx_ep59.py` | 這集合成音效（函式沿用 `../s1-bubbletea/sfx_bt.py`，加了 wah） |
| `ph/` | 5 張 Commons 照片：Bubber Miley（公有領域）、Harlem 夜店地圖 1932（公有領域）、Duke Ellington（公有領域）、Plunger（CC BY 2.0）、Trumpet Plunger Mute（CC BY-SA 4.0） |

## 爵士的配音與對時
爵士的 Reel 不是 GitHub reel-render 做的，是舊產線 jz40：配音＝`mp3/EP<集>.mp3`（只有人聲），每句起點在 `al.json` 的 `sst`；`T`＝每句起點減 0.25 秒。
配樂版＝人聲＋jazz101 `audio.py` 的配樂（mood 照 scenes.txt）＋新音效；音效版＝人聲＋音效；都 loudnorm I=-14。

## 渲染
`python3 ep59.py thumbs 0.6,3.5,... sheet.jpg` 先看縮圖；正式用 mkfifo 直接餵 ffmpeg（不要寫 raw 檔，一集 1,374 格約 8.5GB），兩段並行再 concat。
