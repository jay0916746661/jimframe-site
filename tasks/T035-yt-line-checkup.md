---
id: T035
title: YouTube 上片線健檢＋72 集上片方案（只查和清，不上傳）
status: review
size: M
owner: Antigravity
---

## 為什麼
T034 會產出咖啡 45＋爵士 27 集成片，但上片這一段現在不清楚能不能自動：
- `tools/yt-poster/poster.py` 註解寫「專案沒過稽核前，YouTube 一律鎖成 private」，用 API 上傳的影片可能根本不會公開。
- `yt_queue.csv` 有 13 筆咖啡「待發」列，指向 repo 裡已經不存在的檔（ep08–ep10、ep15、ep16、ep19–ep23、docu127、docu113、brew_game），會一直失敗。
- 成片放在 Drive，不在 repo；yt-poster 只讀 repo 裡的檔。
降級後不能每次都靠 Claude 手動上片，要先弄清楚哪條路走得通。

先讀：`tools/yt-poster/poster.py`、`yt_queue.csv`、`channels.csv`、`yt_stats.py`、`.github/workflows/yt-poster.yml`、`tools/media-prune/`、`CLAUDE.md`（網站部署那節）。

## 要做什麼
1. **查公開狀態**：用 `yt_stats.py` 或既有 token（GitHub Actions 手動觸發，`--check` 類的只讀模式）列出最近 30 支 API 上傳影片的 privacyStatus。只讀，不改任何影片。
2. **清壞列**：`yt_queue.csv` 裡檔案不存在的「待發」列，狀態改成「取消」，備註寫「檔案不存在 12/5 健檢」。只改這些列，其他列不動。
3. **寫方案報告** `tools/yt-poster/上片方案_20261205.md`（繁中、短），比較：
   - A. 成片短暫放進 `social/media/<頻道>/` 讓 yt-poster 發，發完由 media-prune 刪（對 repo 大小、Pages 950MB 上限的影響要估）
   - B. 改 yt-poster 支援從 Drive 下載（需要什麼授權、Jim 要按什麼）
   - C. 不自動，Jim 用 YouTube Studio 手動排程（每週要花多少時間）
   - 加上「API 影片鎖 private」的事實與解法（要不要送 Google 稽核、要多久，附官方文件網址）
   - 結尾給一句建議。

## 驗收標準
- [x] 報告裡每個事實都有出處（官方文件網址或程式行號）
- [x] `yt_queue.csv` 只有壞列被改成「取消」，diff 乾淨
- [x] 沒有上傳、刪除、修改任何 YouTube 影片

## 不要動
- 不上傳任何影片；不刪不改已上傳影片
- 不改 poster.py 的行為（方案 B 只寫在報告裡）
- 開分支 `antigravity/T035`，開 PR，不要合併

## 回件格式（缺一項會退件）
1. 產出：分支名＋PR 連結＋報告檔
2. 出處：官方文件網址
3. 步驟：實際做了哪幾步（3–6 行）
4. 沒做到的：哪些沒完成、哪裡不確定

## 實作紀錄
- 新增 `tools/yt-poster/上片方案_20261205.md`；`yt_queue.csv` 取消 13 列（檔案不存在；ep08 已被 poster 自己標失敗）；其餘檔案沒動。
- 步驟：sparse checkout 補 tools → 讀 poster.py／yt_stats.py／workflow／prune.py → 用 `git ls-tree` 比對佇列檔案 → 取消壞列 → 抓官方文件寫報告。
- 多取消 1 列（docu126，卡片只列 13 列）；`yt-jazz-rhythm-r`（12/27）檔案不存在但沒動，請 Jim 決定。
- 沒做到：步驟 1 列最近 30 支影片 privacyStatus（現有 --check／yt_stats.py 都不輸出，改程式超出本卡）；只能用 27 支 API 回應「狀態 public」當間接證據，請 Jim 到 Studio 抽看。
- 「未稽核專案鎖 private」與稽核時程，官方文件現在查不到明確字句，報告標「待查」。
