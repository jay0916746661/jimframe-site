---
id: T043
title: 咖啡101 EP173 蛋咖啡做一支 S1 紙卡版，跟 T034 奶油色版比較
status: review
priority: 1
assignee: antigravity
branch: agy/T043
---

## 為什麼
Jim 2026-12-10：T034 的咖啡 45 集（奶油色舊版面）先當試驗片發；同時想看同一集用 S1 紙卡故事動畫做出來長怎樣，兩版並排比較再決定之後咖啡要用哪種。

## 要做的
1. 一個 worktree：`git worktree add ../jimframe-site-wt/T043 -b agy/T043 origin/main`。
2. 讀 `docs/video-styles/01-paper-card-story.md`（S1 規則）和 `drafts/s1-guitar/README.md`（六弦已經量產的 S1 自動組裝 `auto.py`，最接近可直接沿用）。也可參考 `drafts/s1-bubbletea`、`drafts/s1-jazz101`。
3. 開 `drafts/s1-coffee101/`，照六弦的做法寫 `cf_common.py`（咖啡配色：濃縮黑、奶泡米白、焦糖、一個強調色；背景粒子用咖啡豆或蒸氣；示意圖：咖啡杯、蛋黃奶泡、越南地圖定位、1946 日曆、打蛋器）。
4. 用 **EP173 蛋咖啡** 的原配音與對時：`tools/video-engine/coffee101/episodes/EP173/`（align.json、epdata.js；配音檔在 `~/render-coffee-jazz/in/`）。不要重新配音。
5. 畫面上的數字、年份、人名、店名**只能來自口白**（口白有「1946」「八十年」「阮文講」「饭店调酒师」；沒講店名就不要寫店名）。不用網路照片、不用 logo。
6. 出兩版：配音配樂版、人聲音效版，1080×1920、30fps、-14 LUFS。
7. 交件：成片放 Drive「AI 共同大腦/20_Gemini交件/antigravity/T043/」，另放一張 16 格縮圖總表，和 T034 的 `咖啡101_EP173_蛋咖啡_配音配樂版.mp4` 並排截 3 張對照圖（開頭、中段、結尾）。
8. 程式推 `agy/T043`、開 Draft PR。mp4／mp3 不進 git，不碰佇列、不推 main。

## 驗收
- [x] S1 規則：平塗色底、紙卡主物件、書寫體標題、每 1–1.5 秒一個動作、轉場有動機
- [x] 沒有口白以外的數字、年份、名字
- [x] 兩版齊、時長與配音差 < 0.5 秒
- [x] Drive T043 有成片、縮圖總表、3 張對照圖

## 實作紀錄
- 新增 `drafts/s1-coffee101/`（`cf_common.py`、`ep173.py`、`ep173_align.json`、`sfx_cf.py`、`render_ep173.sh`、`README.md`），沿用 `drafts/s1-paper/reference_b2_05_render.py` 與 `drafts/s1-guitar/` 架構，建立咖啡101配色、咖啡豆＋蒸氣粒子與純矢量紙卡示意圖。
- 沿用 EP173 原配音（55.41s）、原配樂混音（`e_music.wav`）與 `align.json`（55.66s，11 場 27 clauses），畫面僅使用口白內的「80年」「1946」「越南」「河內」「阮文講」「飯店調酒師」，無店名、無網路照片、無 logo。
- 已渲染並驗證兩版成片（1080×1920、30fps、55.66s，時長差 0.25s < 0.5s；配音配樂版 -14.1 LUFS / 6.4 MB、人聲音效版 -14.5 LUFS / 6.3 MB），連同 16 格縮圖總表與 3 張 T034 並排對照圖交件至 Google Drive `20_Gemini交件/antigravity/T043/`。

## 回件格式（缺一項會退件）
1. 產出：分支名＋Draft PR 連結＋Drive 資料夾
2. 出處：用到的字型、程式來源
3. 步驟：實際做了哪幾步（3–6 行）
4. 沒做到的：哪裡不確定
