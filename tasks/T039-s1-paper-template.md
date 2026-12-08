---
id: T039
title: S1 紙卡故事動畫模板化（雙人舞先用，之後藝術101、爵士101 沿用）
status: ready
priority: 1   # 12/8 Jim：最優先，先做 T039，做完再回 T036／T037
size: M   # 一兩小時，可能要分兩次 PR
---

> **12/8 插隊：** 12/13 Claude 降級前要有模板，Antigravity 收到這張卡請先做，T036、T037 暫緩。

## 為什麼
Jim 要把雙人舞（socialdance101）的新影片改成 S1 紙卡風，並讓藝術101、爵士101 之後也能用。目前只有一支手寫的試驗片（`drafts/s1-paper/`），每集都要手寫場景，Claude 做一集約 1% 週用量。12/13 起 Claude 降級，要把「做」交給 Antigravity 與 GitHub Actions，Claude 每集只抽查。

## 要做什麼
1. 先讀 `drafts/s1-paper/README.md` 與兩支參考檔，並讀 `tools/reel-render/STYLE_GUIDE.md`。
2. 在 `tools/reel-render/s1_paper/` 做成可重用模板：
   - `scenes.py`：把參考檔裡的場景零件寫成函式，至少這幾種：標題大字蓋章（stamp_title）、紙卡照片掉入（photo_card）、年份＋日期數字滾動（number_roll）、兩張卡 VS（vs_cards）、圓點人群（crowd_dots）、劃掉＋脈動圓圈（strike_pulse）、問題頁＋選項膠囊＋帳號（question_cta）、單字大標加小字（big_word）。
   - 集數 JSON（放 `tools/reel-render/episodes/<頻道>/`）：欄位 `tag`、`channel`、`lines`（每句 zh、en、hl 高亮字）、`T`（每句起點秒數與總長）、`palette`、`scenes`（每句對應哪個零件與參數）、`photos`（本機檔名、作者、授權、拍攝年份）、`audio`（沿用原片路徑或 voice.wav）。
   - `render.py`：讀 JSON 渲染，支援 `--start`、`--end` 分段，再串 ffmpeg 合成音效與配音，輸出 1080×1920、30fps、CRF 20、最高 5 Mbps。
   - `sfx.py`：依場景起點排音效（沿用參考實作的合成法）。
   - 安全區：重要元素不放頂 230、底 480、右 230 像素內；字幕固定在 y≈1405。
3. 新增手動 workflow `.github/workflows/s1-render.yml`（不改 `reel-render.yml`）：輸入 `episode` 路徑，2 核心平行渲染兩段，成品上傳到 Release `reel-renders`。
4. 照片：用 `tools/commons-fetch/fetch.py` 的做法抓 Wikimedia Commons，User-Agent 要帶說明，呼叫間隔至少 4 秒，429 就照 `Retry-After` 等待再試（最多 3 次）。每張圖在 JSON 記作者、授權、檔名；影片左上角標「照片：作者｜名稱, 年份｜授權」。
5. 驗收用兩集：
   - **複製試驗片**：用新 JSON 重現 `b2_05_savoy-battle-1937`（Savoy 樂團大戰，原片在 `social/media/socialdance101/b2_05_savoy-battle-1937.mp4`，配音沿用它）。畫面與試驗片大致一致即可。
   - **新做一集**：`b2_08_frankie`（Frankie Manning）。照片用 Commons 找，找不到的場景用圖形場景，不要硬湊。口白與字幕照原片，不改事實。

## 驗收標準
- [ ] `tools/reel-render/s1_paper/` 有 scenes.py、render.py、sfx.py 與說明檔，`python3 -m json.tool` 能讀範例 JSON
- [ ] `s1-render.yml` 手動跑成功，PR 說明有 Release 網址（兩集各一）
- [ ] 試驗片重現版和 Jim 手上的 `sd101_trial_b2_05_S1_photos.mp4` 對照，PR 說明寫出差異
- [ ] b2_08 新集每張圖有授權欄；找不到圖的場景在 PR 說明列出
- [ ] 口白與字幕和原片一致（PR 說明貼差異，或寫「無改動」）
- [ ] 重要元素都在安全區內（PR 說明附 6 格以上截圖）
- [ ] PR 說明寫出「新增一集大約要花的時間與要改的檔案」，讓之後能估用量
- [ ] `node scripts/smoke.mjs` 通過

## 不要動
- 不改 `render_reel.py`、`reel-render.yml`、STYLE_GUIDE、motion-fx 程式本身
- 不排進 `ig_queue.csv`、不發文、不替換任何已排程的影片
- 不 commit mp4／mp3（成品只在 Release）；照片檔只放 `tools/reel-render/s1_paper/photos/`，每張小於 1MB
- 不 push main；分支 `antigravity/T039`

## 實作紀錄
（Antigravity 完成後填寫）
