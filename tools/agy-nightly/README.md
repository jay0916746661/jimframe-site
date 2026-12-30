# agy-nightly（Mac 每晚自動跑任務卡）

每天凌晨 **01:30** 檢查 `queue.txt`，挑選第一張 `status: open` 的任務卡，透過 Antigravity CLI（`agy -p`）在 `agy/<卡號>` 分支完成實作並開 PR，供 Jim 隔天早上審查。

## 安全護欄
- **只挑 `status: open` 的卡**：`backlog`、`review`、`done` 會自動略過，不會提前開工。
- **open PR 達 2 個就停**：用 `gh pr list --author @me --state open` 計算，避免積壓未審 PR。
- **不用 `--dangerously-skip-permissions`**：改用 `--mode accept-edits` 與 `--print-timeout 90m`（實測此帳號不支援 `--mode auto`）。
- **只開 `agy/<卡號>` 分支並開 PR**：不合併、不推 `main`、不發真實社群貼文、不提交 `.mp4/.mp3`、不動 `photos/`、`videos/`、佇列 CSV 與任何金鑰。
- **沿用既有 sparse-checkout**：`git pull --ff-only` 不會下載 `photos/` 與 `videos/`。

## 1. 安裝並啟用排程
確認 `agy` 已在本機登入過（`agy --version` 有回應即可），再把 plist 複製到 `~/Library/LaunchAgents/` 並載入：

```bash
mkdir -p ~/Library/LaunchAgents ~/Library/Logs/agy-nightly
cp /Users/jimlin/Projects/jimframe-site/tools/agy-nightly/com.jimframe.agy-nightly.plist ~/Library/LaunchAgents/
launchctl load ~/Library/LaunchAgents/com.jimframe.agy-nightly.plist
```

確認是否已掛上：

```bash
launchctl list | grep agy-nightly
```

## 2. 暫停與重新啟用
暫停排程：

```bash
launchctl unload ~/Library/LaunchAgents/com.jimframe.agy-nightly.plist
```

重新啟用：

```bash
launchctl load ~/Library/LaunchAgents/com.jimframe.agy-nightly.plist
```

## 3. 查看 log
每次執行的紀錄會寫到 `~/Library/Logs/agy-nightly/<日期>.log`（例如 `2026-12-09.log`）：

```bash
tail -n 100 ~/Library/Logs/agy-nightly/$(date +%Y-%m-%d).log
```

若要看 `launchd` 層級的輸出：

```bash
cat ~/Library/Logs/agy-nightly/launchd-stderr.log
```

## 4. 加卡到佇列
編輯 `tools/agy-nightly/queue.txt`，一行填一張卡的 ID（例如 `T023`）。
- 只有 `tasks/<ID>-*.md` 裡標記為 `status: open` 的卡會被執行。
- 執行完成後，腳本會自動將該卡移至 `tools/agy-nightly/done.txt`。

## 5. 手動測試
直接執行一次（會照規則檢查 open PR 上限）：

```bash
/Users/jimlin/Projects/jimframe-site/tools/agy-nightly/run_next.sh
```

若 headless 模式遇到工具權限被軟拒絕（soft-denied），可依 [Antigravity CLI Headless 文件](https://antigravity.google/docs/cli/headless) 在 `~/.gemini/antigravity-cli/settings.json` 的 `permissions.allow` 加入白名單指令，**不要**改用 `--dangerously-skip-permissions`。
