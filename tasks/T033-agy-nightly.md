---
id: T033
title: Mac 每晚自動跑下一張任務卡（agy 指令版）
status: backlog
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
- [ ] 手動跑一次 `run_next.sh`（佇列只放一張測試用的小卡）能完成並留下 log
- [ ] open PR 達 2 個時腳本會停，不會再開新的
- [ ] 腳本和 plist 裡沒有任何 token、密碼
- [ ] README 寫清楚暫停方法（`launchctl unload ...`）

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
（Antigravity 完成後填寫）
