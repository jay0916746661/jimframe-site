# 網頁版 Claude Code 試片說明（2026-12-05）

這是一次**網頁版試跑**，只做兩集：咖啡101 EP173、爵士101 EP188。目的是確認 Claude Code 網頁版（claude.ai/code）能不能在這個 repo 裡完成渲染。完整 72 集的規則仍以同目錄的《Claude_Max_渲染派工單_咖啡爵士_20261205.md》為準；本檔只補充網頁版的輸入與輸出路徑。

## 範圍

- 只渲染這兩集，其他集不要動。
- 音檔、口白稿、對時資料都已放在本分支的 `render-inputs/20261205/`，不必連到 Google Drive。
- 集數編號兩邊會重號（兩邊都有 EP188），請用子資料夾區分：`咖啡101/`、`爵士101/`。

## 輸入

| 集 | 音檔 | 口白稿 | 對時 |
|---|---|---|---|
| 咖啡101 EP173 | `render-inputs/20261205/咖啡101/EP173.mp3` | `render-inputs/20261205/咖啡101/EP173.txt` | `render-inputs/20261205/咖啡101/coffee_timing_EP173.json`（12/3 已對時，可直接用；最後 4 秒請抽查） |
| 爵士101 EP188 | `render-inputs/20261205/爵士101/EP188.mp3` | `render-inputs/20261205/爵士101/EP188.txt` | 沒有現成對時，請依派工單用引擎自己跑 |

其他參考檔（同一目錄）：派工單、72 集清單 CSV、12/3 配音核對 md。

## 輸出（本分支允許 commit 這兩支試片）

- `render-outputs/20261205/咖啡101/EP173.mp4`（配音配樂版主檔；若同時做人聲音效版，放同資料夾並在檔名加 `_人聲音效版`）
- `render-outputs/20261205/爵士101/EP188.mp4`（同上）
- 規格照派工單：1080×1920、30fps、H.264、AAC、中英雙語字幕。長度對齊音檔。
- **只有這兩支試片 mp4 可以 commit 到本分支** `claude/render-coffee-jazz-20261205`。不要把 mp3 以外的大量媒體、也不要把其餘 70 集的成品推進 repo。
- 進度與卡關寫在 `render-outputs/20261205/渲染進度.md`。

## 不要做的事

- 不上傳、不發佈、不排程（YouTube／IG／Threads／FB 都不要）。
- 不改任何佇列（`tools/yt-poster/yt_queue.csv`、IG／Threads／FB 佇列、upload_plan.csv）與集數進度總表。
- 不觸發、不重跑 GitHub Actions；不合併 PR；不 force push；不動 `main`。
- 不呼叫付費 API、不重配音、不改口白。
- 金鑰、token、密碼一個字都不要寫進檔案、commit 或訊息。

## 做法提示

- 製作流程沿用 `tools/video-engine/jazz101/`（SOP 見該目錄 README）。`shot.js` 寫死了 Linux 雲端路徑，網頁環境請改成本機可用路徑。
- 畫面風格照派工單第 4 節：爵士用原引擎；咖啡用同一引擎換成奶油白加焦糖棕。
- 先做完兩支、寫進度檔、把試片 mp4 與進度檔 commit 並 push 本分支。開 PR、合併都留給 Jim，不要自己做。
