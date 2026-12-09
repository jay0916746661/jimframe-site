---
id: T041
title: JimFrame 攝影 IG 三種風格試驗片（S0／S1／S2 各一支）
status: open
size: M   # 一兩小時
owner: Antigravity（Mac，因為要讀 photos/ 與存 Google Drive）
---

## 為什麼
Jim 想知道攝影帳號 jimframe 的 Reel 用哪種風格比較有觀看。用同一組照片做三支風格不同的 Reel，當試用 Reels（只推非追蹤者）發，72 小時後比觀看與分享（T032 會自動比）。

## 素材
- 照片：`photos/1205/`（最新一場活動，約 600 張）。從中挑 12–15 張最好的：清楚、有動作、表情好、不閉眼、不糊。三支用**同一組**照片。
- 音樂：無版權配樂（可用 `tools/video-styles/sfx_synth.py` 做音效，配樂用 repo 內既有的免版權素材，沒有就不放音樂、只放音效）。不要用有版權的歌。
- 風格說明：`docs/video-styles/01-paper-card-story.md`（S1）、`docs/video-styles/02-collage-mixed-media.md`（S2）、`docs/video-styles/trial-and-usage.md`。程式範例：`tools/video-styles/`。

## 要做什麼
1. 做三支 9:16、1080×1920、15–20 秒的 Reel，**一支只用一種風格，不混**：
   - `jimframe-1205-s0`：現行版，照片依序淡入淡出＋慢推。
   - `jimframe-1205-s1`：S1 紙卡故事動畫（平塗色底、紙卡照片掉入、每 1–1.5 秒一個動作）。
   - `jimframe-1205-s2`：S2 拼貼雜誌風（紙張質感、剪報照片、手作逐格）。
   - 三支開頭 1 秒都要有活動名稱或日期「12.05」與 `JimFrame`；結尾一張「完整相簿在 JimFrame 網站」。
2. 成片存到 Google Drive 桌面版同步資料夾「我的雲端硬碟/AI 共同大腦/20_Gemini交件/antigravity/T041/」，另存每支的 4 張縮圖（第 1、5、10、15 秒）。
3. 在 PR 裡只放：產生影片的腳本（`tools/video-styles/jimframe/`）＋一份 `drafts/jimframe/T041_trials.md`，列三支的檔名、Drive 路徑、建議文案（一句＋活動名＋「完整相簿在主頁連結」），以及每支用了哪幾張照片。

## 驗收標準
- [ ] 三支都在 Drive 的 T041 資料夾，各 15–20 秒、9:16
- [ ] 三支用同一組照片，每支只有一種風格
- [ ] 沒有閉眼、糊掉、構圖切到頭的照片
- [ ] PR 沒有 mp4／mp3、沒動 `photos/` `videos/` 和任何佇列 csv
- [ ] PR 說明最後有 `## 產出`（花多久、交了什麼、Drive 路徑）

## 不要動
- 佇列檔（排程由 Claude 審完片再寫）、`photos/` `videos/` 既有檔
- 不發文、不合併、不推 main、不放金鑰

## 實作紀錄
（完成後填寫）
