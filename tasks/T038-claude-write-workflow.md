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
- [x] Actions 頁看得到「Claude 寫稿（手動，用 API）」，欄位和 gemini-write 一樣
- [x] 沒設 `ANTHROPIC_API_KEY` 時執行，summary 顯示「缺少 ANTHROPIC_API_KEY」並正常結束
- [x] 程式裡、log 裡都沒有金鑰明文
- [x] 只新增或修改 `drafts/`、`.github/workflows/claude-write.yml`、`docs/自動駕駛手冊.md`、這張卡
- [x] `node scripts/smoke.mjs` 通過

## 不要動
- 佇列檔（ig_queue.csv、queue.csv、yt_queue.csv）
- gemini-write.yml 本身
- `photos/`、`videos/`
- 不合併、不推 main

## 實作紀錄
- 2026-12-08（分支 `agy/T038`）：
  - 新增 `.github/workflows/claude-write.yml`：name 設為「Claude 寫稿（手動，用 API）」，沿用 `gemini-write.yml` 的欄位（`channel`、`kind`、`topic`、`count`、`tts`），並將 `search` 改為 `check`（勾選時於稿末加「自我查證表」）。
  - 以內嵌 Python 腳本直接沿用 `tools/gemini-writer/write.py` 與 `tools/gemini-writer/channels/` 規則檔，補上四條 Claude API 補充規則（繁體中文台灣用語、官方原文不自創譯名、數字寫出處網址、查不到換題不寫「待查」）。
  - 呼叫 Anthropic Messages API（`https://api.anthropic.com/v1/messages`，`x-api-key`、`anthropic-version: 2023-06-01`、`max_tokens: 8000`），模型讀取 Variable `CLAUDE_MODEL`（預設 `claude-sonnet-5-5`）；重試上限 2 次；缺少 `ANTHROPIC_API_KEY` 或 API 錯誤時在 workflow summary 印出一行中文原因後正常結束（exit 0），且不輸出金鑰明文。
  - 輸出至 `drafts/<頻道>/`，檔名加上 `_claude`，commit 訊息為 `Claude API 草稿：<頻道> <種類>`。
  - 更新 `docs/自動駕駛手冊.md`，補上「Claude API 寫稿」操作說明與 `ANTHROPIC_API_KEY`／`CLAUDE_MODEL` 設定方式。
  - 本地驗證：YAML 語法檢查、無金鑰情境（summary 印出「缺少 ANTHROPIC_API_KEY」且 exit 0）、Mock API 成功與 HTTP 500 重試上限（共呼叫 3 次且脫敏金鑰）皆通過；`node scripts/smoke.mjs` 桌機 1280px 與手機 390px 皆通過。
