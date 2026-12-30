---
id: T030
title: 四個頻道的「私訊目的地」整理頁（香水、六弦、觀光客、哲學）
status: review
size: M
---

## 為什麼
12/2 起留言關鍵字自動回覆改成全頻道（`tools/meta-poster/autoreply_channels.csv`），但香水101、六弦101、觀光客沒說的事、哲學101 沒有網站可以私訊過去，那幾列只能先關著。每個頻道做一頁「整理頁」，就能打開這 4 列，把看過影片的人帶到可以收藏、訂閱的地方。

## 要做什麼
- 新增 4 個單一靜態頁（照 `AGENTS.md`：只用 cdnjs、繁體中文、390px 不橫捲、不放金鑰）：
  - `perfume101/index.html`：九大香調對照表（Cologne、Fougère、Chypre、Aldehydic、Leather、Amber、Aquatic、Gourmand、Woody；內容照 `drafts/perfume101/範例_輪播_九大香調.md`，只用那份的事實）
  - `guitar101/index.html`：名琴清單（從 `tools/meta-poster/ig_queue.csv` 裡 account=theguitarstory101 的貼文，每則取第一行當標題＋IG 連結 post_id 有的話）
  - `untold/index.html`：熱門景點清單（account=untold.trip0，同上做法，依地點分組）
  - `philosophy101/index.html`：哲學家清單（account=philosophy101.tw，同上）
- 每頁最上面一句話說這是什麼；最下面「追蹤 @帳號」＋電子報表單位置先留空 div（id="subscribe"）。
- 清單頁用 Python 腳本 `tools/landing/build.py` 從佇列 CSV 產生，之後重跑就會更新；不要手寫清單。
- 改 `tools/meta-poster/autoreply_channels.csv`：perfume101tw／theguitarstory101／untold.trip0／philosophy101.tw 四列填 link（`https://jay0916746661.github.io/jimframe-site/<目錄>/`）、dm_text、public_ok、public_fallback（照 art101 那列的寫法），enabled 改 1。

## 驗收標準
- [x] 4 頁在 390px 寬不橫捲，`python3 -m http.server` 打開正常
- [x] `python3 tools/landing/build.py` 重跑結果一樣（可重複）
- [x] 頁面上沒有佇列裡沒有的事實；沒有自己翻譯的名稱
- [x] autoreply_channels.csv 用 QUOTE_ALL，4 列 enabled=1 且 link 開得起來
- [x] `node scripts/smoke.mjs` 通過

## 不要動
- `photos/` `videos/` `social/media/`、`ig_queue.csv`（只讀）、其他頻道的列

## 實作紀錄
- 新增 `perfume101/index.html`（依 `drafts/perfume101/範例_輪播_九大香調.md` 製作九大香調對照表）與 `tools/landing/build.py`，從 `tools/meta-poster/ig_queue.csv`（搭配 `social/insights/ig_insights_*.csv` 取得實際 IG permalink）自動產生 `guitar101/index.html`（93 則）、`untold/index.html`（65 則，依地點分組）、`philosophy101/index.html`（233 則），每頁皆含開頭一句話說明、底部「追蹤 @帳號」與空 `<div id="subscribe"></div>`。
- 更新 `tools/meta-poster/autoreply_channels.csv`（維持 UTF-8 BOM 與 `QUOTE_ALL`），開啟 `perfume101tw`、`theguitarstory101`、`untold.trip0`、`philosophy101.tw` 4 列並補齊 `link`、`dm_text`、`public_ok`、`public_fallback`，未改動其他頻道列。
- 驗證：連續執行 `python3 tools/landing/build.py` 兩次比對 SHA-256 完全一致；本地 `python3 -m http.server` 搭配 Playwright 實測 4 頁在 1280px 與 390px 皆無錯誤且水平捲動為 0px；`node scripts/smoke.mjs` 桌機與手機皆通過。
- 沒做到：4 個網址需等 PR 合併進 `main` 並完成 GitHub Pages 部署後，線上公開網址才會生效（本地 http.server 已驗證全部 200 正常開啟）。
