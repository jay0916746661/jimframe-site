# 咖啡101｜S1 紙卡故事動畫試做包（T043：EP173 蛋咖啡）

依 `docs/video-styles/01-paper-card-story.md`（S1 規則）與 `drafts/s1-guitar/`、`drafts/s1-paper/reference_b2_05_render.py` 結構建立，用於與 T034 奶油色版並排比較。

## 視覺設定（`cf_common.py`）
- **配色（每場換色、相鄰不同）**：濃縮黑 `#241610`、深焙棕 `#44281A`、奶泡米白 `#F2E8D6`、焦糖 `#BC7234`、紅磚強調色 `#A62E22`、蛋黃金 `#F2BC42`。
- **背景粒子**：緩慢漂浮旋轉的咖啡豆＋上升熱蒸氣波浪。
- **純矢量紙卡示意圖**：蛋咖啡杯（動態奶泡與蒸氣）、生蛋黃碗／綿密奶蓋、高速打蛋器、越南 S 形地圖與河內定位、1946 復古撕頁日曆、鮮奶短缺劃叉瓶、飯店調酒師名牌卡、卡士達醬與提拉米蘇甜點卡、小咖啡店雨棚卡（不寫店名、不用網路照片、不用 logo）。
- **字型**：中文 `NotoSansCJKtc-Bold`／`NotoSansCJKtc-Black`／`NotoSerifCJKtc-Black`；英文書寫體 `GreatVibes.ttf` 與斜體 `CormorantIt.ttf`（沿用 `../s1-bubbletea/fonts/`）。

## 配音與對時
- 原配音：`~/render-coffee-jazz/in/咖啡101/EP173.mp3`（55.41s）
- 原配樂床混音：`~/render-coffee-jazz/work/coffee_EP173/e_music.wav`（55.66s）
- 原對時：`ep173_align.json`（複製自 `tools/video-engine/coffee101/episodes/EP173/align.json`，55.66s，11 場、27 clauses）

## 執行方式
```bash
chmod +x drafts/s1-coffee101/render_ep173.sh
drafts/s1-coffee101/render_ep173.sh
```
產出（mp4 與圖檔皆不進 git）會直接存至 Google Drive：`AI 共同大腦/20_Gemini交件/antigravity/T043/`。
