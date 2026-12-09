# 六弦101｜S1 紙卡版製作包（2026-12-09 試做 EP46、EP47）

風格規則見 video-style-library 技能 `styles/01-paper-card-story.md`（S1），一集只用 S1。
共用函式沿用 `../s1-paper/reference_b2_05_render.py`；字型沿用 `../s1-bubbletea/fonts/`。

## 這個頻道的視覺（第一集定的，Jim 看過再定版）
- 配色：深木 `#3B2418`、米白 `#EFE4CC`、日落橘 `#D9772B`（sunburst 外圈）、靛藍 `#1B2556`、朱紅 `#A8281E`、墨 `#121214`、金 `#F0B35A`；每句換一個底色
- 背景粒子：全片撥片（圓角三角形）慢慢飄（`picks_bg`）
- 示意圖（`gs_common.py`）：琴身剪影（Strat／Tele）、琴頭大小對照、工廠、病歷卡、時間軸、價值長條、一群人、地圖卡（沿用六弦 3D 地圖的航線圖）
- 頂欄：● 集名｜六弦101；照片左上角標「照片：作者｜標題｜授權｜Wikimedia Commons」
- 卡片不從下方滑入（會壓到 y≈1380 以下的字幕），一律從左右或上方進場

## 檔案
| 檔 | 用途 |
|---|---|
| `gs_common.py` | 配色、撥片粒子、示意圖、字幕換行（數字不拆、標點不放行首、避免孤字）、通用 render |
| `ep46.py`、`ep47.py` | 各集 9 個場景（檔頭寫出處） |
| `sfx_gs.py` | 合成音效（沿用手搖飲音色＋撥弦）：`python3 sfx_gs.py 46` |
| `render.sh` | 兩個行程分段渲染、直接接 ffmpeg（不存 raw，省空間） |
| `mix.sh` | 配樂版＝人聲＋原配樂床＋音效×0.55；音效版＝人聲＋音效×0.8；量測後補到 -14 LUFS |
| `ph/` | 這兩集的 Wikimedia Commons 照片（作者、授權寫在各集 `CRED`） |

## 配音與對時
六弦的稿與配音不在 reel-render：稿是六弦批次的 `scripts/epNN.json`，配音是 ElevenLabs v4 人聲。
對時用原本出片時的語音辨識逐句時間（`epNN_s1timing.json`），人聲軌與配樂床由原出片程式匯出（`epNN_voice.wav`、`epNN_bed.wav`），所以 S1 版跟原版時間完全一致。
（目前這些檔在 Claude 的雲端工作區；要搬到 GitHub 渲染時再一起放進 repo。）

## 已完成
- EP46 Fender 差點只剩日本（12/15 20:00）、EP47 1965 年以前（12/16 20:00）：S1 配樂版同檔名覆蓋 `social/media/theguitarstory101/gs_ep46.mp4`、`gs_ep47.mp4`，佇列不動
