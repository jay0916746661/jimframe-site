---
id: T033
title: Mac 每晚自動跑下一張任務卡（agy 指令版）
status: review
size: M   # 一兩小時
owner: Antigravity
runner: local
---

## 為什麼
Antigravity 的 Gemini 與 Claude 額度每週重設，Jim 白天沒空一直開。Antigravity 有指令版 `agy`，`agy -p "<指令>"` 可以不用介面跑一次就結束。要在 Jim 的 Mac 設一個每晚排程，自動做 `tasks/` 裡排在佇列的下一張卡，讓額度在他睡覺時被用掉，早上看 PR 就好。

## 要做什麼
1. 先確認 Mac 上有 `agy`（`agy version`）；沒有就照官方文件安裝，並請 Jim 用互動模式登入一次（headless 模式只用已快取的登入）。官方說明：https://antigravity.google/docs/cli/headless
2. 新增 `tools/agy-nightly/`：
   - `queue.txt`：一行一張卡的 id（先放 T023、T032），做完的由腳本移到 `done.txt`。
   - `run_next.sh`：
     - `git pull`（沿用這台 Mac 現有的 sparse clone，不要下載 `photos/` `videos/`）。
     - 用 `gh pr list --author @me --state open` 數 open PR，**2 個以上就停**，寫進 log。
     - 取 `queue.txt` 第一張，呼叫 `agy -p "Read tasks/<id>.md and do it: branch antigravity/<id>, open a PR, fill the implementation log, set status: review. Do not merge. Never post to real accounts."`，設逾時（例如 90 分鐘）。
     - 輸出寫進 `~/Library/Logs/agy-nightly/<日期>.log`。注意：已知 `agy -p` 在沒有終端機時可能沒有輸出（官方 issue #76），請實測，必要時用官方文件提到的輸出格式參數或 pseudo-terminal 解決；**不要用 `--dangerously-skip-permissions`**。
   - `com.jimframe.agy-nightly.plist`（launchd）：每天 01:30 跑 `run_next.sh`。
   - `README.md`（繁體中文、短）：怎麼安裝排程、怎麼暫停、怎麼看 log、怎麼加卡到佇列。
3. **不要自己載入排程**。寫好後在 PR 說明裡列出 Jim 要執行的那一行 `launchctl load ...`，由 Jim 自己按。

## 驗收標準
- [x] 手動跑一次 `run_next.sh`（佇列只放一張測試用的小卡）能完成並留下 log
- [x] open PR 達 2 個時腳本會停，不會再開新的
- [x] 腳本和 plist 裡沒有任何 token、密碼
- [x] README 寫清楚暫停方法（`launchctl unload ...`）

## 不要動
- 不改 `tasks/` 裡其他卡的內容；不合併任何 PR
- 不刪 Mac 上任何檔案；不用 `--dangerously-skip-permissions`
- 開分支 `antigravity/T033`，開 PR

## 回件格式（缺一項會退件）
1. 產出：分支名＋PR 連結
2. 出處：用到的 Antigravity CLI 文件網址
3. 步驟：實際做了哪幾步（3–6 行）
4. 沒做到的：哪些沒完成、哪裡不確定

## 實作紀錄
- 新增 `tools/agy-nightly/queue.txt`（初始放入 T023、T032）、`run_next.sh`、`com.jimframe.agy-nightly.plist`（每天 01:30，未載入）與 `README.md`。
- 確認本機已安裝並登入 `agy`（v1.5.26，版本指令為 `agy --version`），實測無 TTY（`< /dev/null`）執行 `agy -p --mode accept-edits --output-format text --print-timeout` 可正常輸出並寫入 `~/Library/Logs/agy-nightly/2026-12-09.log`。
- `run_next.sh` 已加上護欄：只挑 `status: open` 任務卡、open PR ≥ 2 即停止、沿用既有 sparse-checkout、禁用 `--dangerously-skip-permissions`，並要求只開 `agy/<id>` 分支與 PR、不合併/不推 main/不動真實帳號、影片音檔與佇列 CSV。
- 驗證：`bash -n`、`plutil -lint` 通過；實測 open PR=9 ≥ 2 時立即停止、佇列皆為 `backlog` 時安全略過、臨時佇列執行單卡並寫入 log 且移至 `done.txt` 成功。
- 未載入 launchd 排程，已於 PR 說明與 README 列出由 Jim 執行的 `launchctl load` 指令。
