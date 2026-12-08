---
id: T036
title: 庫存表補上新頻道＋修正假警報
status: review
size: S
owner: Antigravity
---

## 為什麼
`tools/stock/channels.csv` 是「每個頻道還有幾天庫存」的依據，但 11 月底之後開的頻道沒寫進去（12/4 全頻道盤點發現），報表看不到它們快斷貨；另外愛情說明書已改名成台灣山與海，卻還會亮紅燈（假警報）。

## 要做什麼
1. 先比對 `tools/meta-poster/ig_queue.csv`、`tools/threads-poster/queue.csv` 裡出現過的所有帳號，跟 `channels.csv` 的 account 欄比，列出缺的帳號（預期至少有 camerakong.tw、flower.origins、untold.rent、carhistory.tw，以及直女日記的帳號，請以佇列裡的實際寫法為準）。
2. 把缺的補進 `channels.csv`，`per_week` 用該帳號最近 14 天佇列的實際每週則數估算，並在 name 欄寫中文頻道名。
3. 查愛情說明書／台灣山與海的紅燈原因（舊帳號名 love.manual.tw 與新名稱對不上，或其他原因），修正 `stock.py` 或 `channels.csv`，讓報告不再誤報。
4. 跑一次 `python tools/stock/stock.py`，把新的 `report.md` 一起 commit。

## 驗收標準
- [x] 佇列裡每個有發文的帳號都在 `channels.csv`
- [x] `report.md` 不再把台灣山與海誤報成紅燈（或報告裡寫清楚為什麼仍是紅燈）
- [x] 沒有改動任何佇列檔

## 不要動
- 不改 `ig_queue.csv`、`queue.csv`、`fb_queue.csv`
- 開分支 `antigravity/T036`，開 PR，不要合併

## 回件格式（缺一項會退件）
1. 產出：分支名＋PR 連結
2. 出處：用了哪些檔、哪幾行判斷
3. 步驟：實際做了哪幾步（3–6 行）
4. 沒做到的：哪些沒完成、哪裡不確定

## 實作紀錄
- 改動檔案：`tools/stock/channels.csv`、`tools/stock/report.md`、`tasks/T036-stock-new-channels.md`（未動任何佇列檔與 `stock.py`）。
- 補入 6 個有發文但漏列的帳號：`camerakong.tw`（相機控）、`flower.origins`（花語之外）、`untold.rent`（房東沒說的事）、`zhinv.diary`（直女日記）、`drinkstory.tw`（酒精的故事）、`taipei.mapbook`（台北腳下）；`per_week` 依過去 14 天佇列實際則數估算（待查／新開播頻道未來 14 天排程較高，已寫進備註）。
- 假警報原因：`channels.csv` L7 仍留著已改名的舊列 `love.manual.tw`（`mbs_until=2026-11-04`），移除該列後，台灣山與海（`taiwan.mountainsea`）正常顯示 ✅（11 天）。
- 驗證：執行 `python3 tools/stock/stock.py` 成功產出 2026-12-08 的 `report.md`，並抓出直女日記剩 5 天（⚠️）。
- 未列入：`carhistory.tw` 在 IG／Threads 兩個佇列皆未出現；`astro_labtw` 僅有 14 筆「暫停」列（已改名雙北週末地圖）；`tech101_ai` 為哲學101 舊名（已在 `philosophy101.tw` 列備註）。
