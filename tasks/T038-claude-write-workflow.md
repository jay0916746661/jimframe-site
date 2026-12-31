---
id: T038
title: 新增 claude-write.yml（用 Claude API 寫稿，跟 gemini-write.yml 同一套）
status: review
size: S
---

## 為什麼
Claude 訂閱額度要省，但 Jim 另外有 Claude API。做一個跟 gemini-write.yml 一樣的手動 workflow，讓 Jim 在 GitHub Actions 頁按一下就用 Claude API 寫稿或查證，不吃 Claude 對話額度。

## 要做什麼
- 複製 `.github/workflows/gemini-write.yml` 成 `.github/workflows/claude-write.yml`，name 改成「Claude 寫稿（手動，用 API）」。
- 輸入欄位照抄（channel、kind、topic、count、tts），`search` 改成 `check`：勾了就在稿子後面多一段「自我查證表」（則數｜可疑說法｜理由｜建議）。
- 呼叫 Anthropic Messages API（`https://api.anthropic.com/v1/messages`，header `x-api-key`、`anthropic-version: 2023-06-01`）。
  - 金鑰：Secret `ANTHROPIC_API_KEY`（Jim 自己貼，不寫進任何檔案）。
  - 模型：Variable `CLAUDE_MODEL`，沒設就用 `claude-sonnet-5-5`。
  - `max_tokens` 8000。
- 提示詞沿用 gemini-write 用的頻道規則檔（同一份），並加這幾條：繁體中文台灣用語；人名地名作品名用官方原文、不加自創中文譯名；數字要寫出處網址；查不到就換題、不寫「待查」。
- 輸出跟 gemini-write 一樣存到 `drafts/<頻道>/`，檔名加 `_claude`，commit 訊息寫「Claude API 草稿：<頻道> <種類>」。
- 失敗時（沒金鑰、API 錯誤）在 workflow summary 印出一行中文原因就結束，不要重試超過 2 次。
- 在 `docs/自動駕駛手冊.md` 加一段「Claude API 寫稿」：怎麼按、要設哪個 Secret。

## 驗收標準
- [ ] Actions 頁看得到「Claude 寫稿（手動，用 API）」，欄位和 gemini-write 一樣
- [ ] 沒設 `ANTHROPIC_API_KEY` 時執行，summary 顯示「缺少 ANTHROPIC_API_KEY」並正常結束
- [ ] 程式裡、log 裡都沒有金鑰明文
- [ ] 只新增或修改 `drafts/`、`.github/workflows/claude-write.yml`、`docs/自動駕駛手冊.md`、這張卡
- [ ] `node scripts/smoke.mjs` 通過

## 不要動
- 佇列檔（ig_queue.csv、queue.csv、yt_queue.csv）
- gemini-write.yml 本身
- `photos/`、`videos/`
- 不合併、不推 main

## 實作紀錄
2026-12-31（Claude，分支 `claude/T038-claude-write-v2`，參考 Antigravity 12/9 的 PR #39 重寫）
- 新增 `claude-write.yml`，更新 `docs/自動駕駛手冊.md`。程式放在 workflow 裡，頻道規則和範本共用 `tools/gemini-writer/`，沒有改到它。
- 跟卡片不同的三處：
  1. 保留 `search`（預設勾選）並另外加 `check`。沒有搜尋就拿不到真的網址，做不到「數字要寫出處網址」。
  2. 預設模型改 `claude-sonnet-5-6`（單價跟 5.5 一樣）。
  3. `max_tokens` 改 16000。模型思考也算在裡面，8000 容易寫到一半被切掉。
- 防編造：程式把草稿裡的網址逐個跟搜尋結果比對，對不上的標 ⚠️；文末附搜尋結果的原文摘句。這只能確認網址是真的，內容仍要人工抽查。
- 驗證：假 API 測試 23 項通過（沒金鑰、401／404／429／500、額度用完、寫到一半、部分失敗、21 個頻道 × 5 種類）；沒金鑰時 summary 顯示「缺少 ANTHROPIC_API_KEY」並正常結束；存檔步驟在本機假遠端跑過。
- 還沒驗證：真的呼叫 Claude API（還沒有金鑰）；Actions 頁的按鈕要合併進 main 才看得到。
- `node scripts/smoke.mjs` 沒跑成：這個環境沒有瀏覽器。這次沒有改到任何網頁檔。
