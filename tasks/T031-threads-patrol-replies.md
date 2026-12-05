---
id: T031
title: Threads 海巡留言用 API 送出（Jim 打 OK 才送）
status: backlog
size: M   # 一兩小時
owner: Antigravity
---

## 為什麼
Jim 每天要用好幾個頻道帳號去 Threads 別人的貼文底下留言（海巡）。現在都在網頁版一則一則送，還要自己登出、登入切帳號，很花時間，也很耗 Claude 用量。
改成：留言草稿寫進一個 CSV，Jim 在 ok 欄打 OK，GitHub Actions 就用各帳號自己的 token 回覆出去，不用切帳號。

背景（2026-12-04 實測）：用 coffeestory101 的 token 呼叫 keyword_search 拿到 HTTP 403。app（JimSocialPoster）要先加權限、重新授權 token。所以這次只要把程式寫好，**預設 dry-run，不真的送出**；權限開好以後再改成正式送。

## 要做什麼
1. 新增資料夾 `tools/threads-patrol/`：
   - `replies.csv`，欄位依序：`id,account,target_url,target_post_id,text,ok,status,reply_id,sent_at,note`
     - `account`：送出用的帳號名稱，跟 `tools/threads-poster/queue.csv` 的 account 寫法一樣（例如 coffeestory101、art101.tw）
     - `ok`：Jim 打 `OK` 才送，其他值一律跳過
     - `status`：`待送`／`已送`／`失敗`／`需權限`／`需貼文ID`
   - 先放 2 列假資料（ok 留空），讓 dry-run 有東西可以跑
2. 新增 `tools/threads-patrol/patrol.py`：
   - token 讀法直接沿用 `tools/threads-poster/poster.py` 的 `load_tokens()`（用 import，不要複製一份，也不要改 poster.py）
   - 只處理 `ok == "OK"` 而且 `status == "待送"` 的列
   - 回覆方式照 Threads 官方文件：先建立 container（`media_type=TEXT`、`text`、`reply_to_id=<target_post_id>`），再 `threads_publish`。寫之前先讀官方文件確認 endpoint 和參數，不要憑記憶寫
   - `target_post_id` 空白、只有 `target_url` 的列：先查官方文件看有沒有正規做法可以從網址拿到貼文 ID。**有**就實作；**沒有**就把這列標 `需貼文ID`，不要用爬網頁或非官方 API
   - 每個帳號每次最多送 20 則；同一帳號每則之間隨機等 60–120 秒（避免被 Meta 判定洗版）
   - 參數：`--dry-run`（**預設開**，只印出會送哪幾則）、`--send`（真的送）、`--account <名稱>`（只跑一個帳號）
   - API 回權限錯誤（403、或訊息有 permission）：該列標 `需權限`，**整個帳號這次就停**，不要重試
   - 暫時性錯誤可以沿用 poster.py 的判斷，最多重試 2 次
   - 送出成功就寫回 `status=已送`、`reply_id`、`sent_at`（台北時間）
   - text 超過 500 字就跳過並寫進 note
3. 新增 `.github/workflows/threads-patrol.yml`：
   - **只能手動觸發**（`workflow_dispatch`），不要排程
   - 輸入：`mode`（dry-run／send，預設 dry-run）、`account`（可留空）
   - 用跟 `threads-poster.yml` 一樣的 secrets 名稱；跑完把更新過的 `replies.csv` commit 回去（訊息：`threads-patrol: update replies`）
4. 寫 `tools/threads-patrol/README.md`（繁體中文、短）：怎麼填 CSV、怎麼按 Actions、權限開好之後要做什麼

## 驗收標準
- [ ] `python tools/threads-patrol/patrol.py --dry-run` 能跑，印出 2 列假資料都被跳過（因為 ok 是空的）
- [ ] 把其中一列 ok 改成 OK、status 改成待送，dry-run 會列出它，而且**沒有**真的呼叫發文 API
- [ ] 沒有 token 的帳號會清楚印出「找不到 token」，不會整支程式掛掉
- [ ] workflow 只有 workflow_dispatch，預設 mode 是 dry-run
- [ ] 程式碼和 CSV 裡沒有任何 token
- [ ] README 寫清楚「從網址拿貼文 ID」查到的結論（可以還是不行，附官方文件連結）

## 不要動
- `tools/threads-poster/poster.py`、`queue.csv`、`threads-poster.yml`（發文佇列每天在跑）
- `tools/meta-poster/` 底下所有檔案
- 不要用 `--send` 跑；不要對任何真實貼文送出留言
- 不要改 main，開分支 `antigravity/T031`，開 PR，等 Jim 合併

## 回件格式（做完貼回給 Jim，缺一項會退件）
1. 產出：分支名＋PR 連結
2. 出處：用到的 Threads 官方文件網址（建立回覆、發布、從網址拿貼文 ID）
3. 步驟：實際做了哪幾步（3–6 行）
4. 沒做到的：哪些沒完成、哪裡不確定

## 實作紀錄
（Antigravity 完成後填寫）
