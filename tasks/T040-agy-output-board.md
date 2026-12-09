---
id: T040
title: Antigravity 產出看板（每天自動更新的一頁）
status: review
size: M   # 一兩小時
owner: Antigravity
---

## 為什麼
Jim 看不到 Antigravity 到底做了什麼：程式在 GitHub PR、試做影片在 Mac 暫存區（`~/.gemini/antigravity/scratch/`）、過程在各對話裡，額度只有總數。要一個手機打開就看懂的頁面，每天自動更新，不靠 Jim 也不靠 Claude。

## 要做什麼
1. **交件規則**（先做）：在 `AGENTS.md` 加一段「Antigravity 交件規則」：
   - 每個 PR 的說明最後要有一段 `## 產出`，三行：`花多久：xx 分`、`交了什麼：一句白話`、`產出連結：PR 以外的檔案位置`。
   - 試做影片、截圖等大檔不進 repo，一律放到 Google Drive 桌面版同步資料夾的「我的雲端硬碟/AI 共同大腦/20_Gemini交件/antigravity/<卡號>/」，在 `## 產出` 寫這個路徑。
   - 之後的任務都在 Antigravity 的 jimframe-site 專案（`~/Projects/jimframe-site`）裡開，不在 scratch 另開 clone。
2. 新增 `.github/workflows/agy-board.yml`：每天 08:00、20:00（台北）＋手動觸發。用內建 `GITHUB_TOKEN`（不用新金鑰）以 REST 抓所有 head 分支以 `agy/` 或 `antigravity/` 開頭的 PR，輸出 `agy-board/data.json`：卡號（從分支或標題抓 T0xx）、標題、狀態（做中／等合併／已合併／關閉）、建立與合併時間、改了幾個檔、PR 說明裡 `## 產出` 三行的內容。只在資料有變時 commit（commit 訊息 `agy-board: update`），這是唯一允許 workflow 直接寫 main 的檔案。
3. 新增 `agy-board/index.html`：單一靜態頁、繁體中文、390px 不橫捲、只用 cdnjs。最上面一行週總結（本週派了幾張、交幾個 PR、合併幾個、等合併幾個）；下面一張卡一列：卡號、白話做什麼、花多久、狀態（顏色）、PR 連結、產出連結。等 Jim 合併的排最上面。
4. 在 `docs/自動駕駛手冊.md` 加一行：看 Antigravity 做了什麼 → 打開 `/agy-board/`。

## 驗收標準
- [x] `AGENTS.md` 有交件規則三點
- [ ] 手動跑一次 `agy-board.yml` 能產出 `data.json`，裡面有 #35、#36（新 workflow 尚未進 `main`，GitHub 尚無法從 PR 分支觸發 `workflow_dispatch`；已於本機實跑同一支 `tools/agy-board/fetch.py` 透過 GitHub REST API 產出 `agy-board/data.json`，內含 #35、#36、#37，合進 `main` 後即可手動觸發）
- [x] `agy-board/index.html` 在 390px 寬看得懂、不橫捲
- [x] `node scripts/smoke.mjs` 通過
- [x] 這個 PR 自己的說明也有 `## 產出` 三行

## 不要動
- 佇列檔（`ig_queue.csv`、`queue.csv`、`yt_queue.csv`）、`photos/`、`videos/`
- 不新增任何金鑰或 Secret；不合併 PR、自己的分支以外不推 main

## 實作紀錄
- 異動檔案：`AGENTS.md`（新增 Antigravity 交件規則三點）、`tools/agy-board/fetch.py`（REST 抓取 `agy/` 與 `antigravity/` PR 並解析 `## 產出`）、`.github/workflows/agy-board.yml`（每日台北 08:00／20:00＋手動觸發，僅在變動時寫入 `agy-board/data.json`）、`agy-board/index.html`、`agy-board/data.json`、`docs/自動駕駛手冊.md`。
- 驗證：`python3 tools/agy-board/fetch.py` 實抓產出 `agy-board/data.json`（含 #35、#36、#37）並確認無變動時不重複寫入；YAML 語法檢查通過；`node scripts/smoke.mjs` 通過（桌機 1280px／手機 390px 各 12 項相簿）；Playwright 實測 `/agy-board/` 在 1280px 與 390px 皆無 JS 錯誤、水平捲動 `0px`。
- 未完成項：`agy-board.yml` 為新增 workflow，依 GitHub Actions 限制需合併至 `main` 後才能執行 `workflow_dispatch` 手動觸發。
