---
id: T032
title: 試驗片 72 小時自動對照（贏 1.5 倍就開 Issue 通知 Jim）
status: review
size: M   # 一兩小時
owner: Antigravity
---

## 為什麼
Jim 的規則（2026-12-04）：每支正片配一支試驗片（`ig_queue.csv` 的 `trial` 欄＝`SS_PERFORMANCE`，id 結尾 `-t` 或 `-exp-t`），晚 15–30 分鐘發。發出 72 小時後比觀看與分享，試驗片贏 1.5 倍以上，Jim 就手動刪正片（API 不能刪）。現在這個比對要靠 Claude 一支支查，降級後做不動，要改成程式每天自己跑。

先讀：`tools/meta-poster/ig_insights.py`、`tools/meta-poster/ig_queue.csv`（看 `trial`、`status`、`post_id` 欄）、`tools/meta-poster/trial_log_coffee.csv`、`social/insights/art101_試驗片對照_第1批.csv`（現有的手動對照表格式）。

## 要做什麼
1. 新增 `tools/meta-poster/trial_compare.py`：
   - 從 `ig_queue.csv` 找出已發（有 `post_id`）、發出滿 72 小時、還沒比對過的試驗片。
   - 配對正片：先看兩份既有對照表有沒有寫明配對；沒有就用 id 去掉 `-t`／`-exp-t` 後同帳號的那一列。配不到的寫進報告「配不到」，不要猜。
   - 用 `ig_insights.py` 既有的抓法取兩支的觀看數與分享數（沿用它的 token 讀法，不要新寫一套）。
   - 結果寫進 `social/insights/trial_results.csv`（欄位：帳號、正片 id、試驗 id、正片觀看、試驗觀看、正片分享、試驗分享、倍數、判定、比對時間）。判定：試驗觀看或分享 ≥ 正片 1.5 倍 →「試驗勝，建議刪正片」；否則「正片保留」。
   - 有「試驗勝」時，開一個 GitHub Issue（標題：`試驗片勝出：<帳號> <id>`），內文列兩支的連結與數字，提醒 Jim 手動刪正片。沒有就不開。
2. 新增 workflow `.github/workflows/trial-compare.yml`：每天台北時間 10:15 跑一次，也可手動觸發；跑完把 `trial_results.csv` commit 回去。
3. 參數 `--dry-run`：只印結果，不寫檔、不開 Issue。

## 驗收標準
- [x] `python tools/meta-poster/trial_compare.py --dry-run` 在沒有 token 的環境會清楚說「沒有 token」並正常結束
- [x] 配對邏輯有測試（假資料：一組 -t 配得到、一組配不到）
- [x] 同一對不會重複比對、不會重複開 Issue
- [x] 程式碼、CSV 裡沒有任何 token

## 不要動
- 不刪任何貼文、不改 `ig_queue.csv` 的既有列
- `ig_publish.py`、`ig_insights.py` 只能 import，不改它們的行為
- 開分支 `antigravity/T032`，開 PR，不要合併

## 回件格式（缺一項會退件）
1. 產出：分支名＋PR 連結
2. 出處：用到的 Instagram Graph API 文件網址（媒體 insights 指標）
3. 步驟：實際做了哪幾步（3–6 行）
4. 沒做到的：哪些沒完成、哪裡不確定

## 實作紀錄
- 新增 `tools/meta-poster/trial_compare.py`：沿用 `ig_insights.py`／`meta.py` 的 token 與 Graph API 抓取邏輯，比對滿 72 小時的 `SS_PERFORMANCE` 試驗片（`-t`／`-exp-t`），結果寫入 `social/insights/trial_results.csv`，勝出（觀看或分享 ≥ 1.5 倍）時開 GitHub Issue 提醒 Jim 手動刪正片；支援 `--dry-run` 與重複比對／重複開 Issue 防護。
- 新增 `.github/workflows/trial-compare.yml`：每天台北時間 10:15（UTC 02:15）自動執行，支援 `workflow_dispatch`（含 `dry_run` 選項），並只 commit `social/insights/trial_results.csv`。
- 新增 `tools/meta-poster/trial_compare_test.py`：7 項不打網路單元測試全數通過（配對、72 小時門檻、1.5 倍判定、防重複比對與防重複開 Issue、`--dry-run`、無 token 正常結束、無 token 外洩、workflow 設定）。
- 實測 `META_USER_TOKEN="" python3 tools/meta-poster/trial_compare.py --dry-run` 清楚輸出「沒有 token」並以 exit code 0 結束；未實打線上 Meta API（本機無 token，待合併後透過 Actions 手動觸發驗證）。
