# 系統健康日報 2026-12-02 00:02（台北）

這份每天自動更新（watchdog.yml）。🚨 有「新」問題時才會在 GitHub Issue〈🚨 系統需要處理〉通知你。

## 現在的問題（15 件，其中 12 件是新的）

- 🔴 庫存：愛情說明書 只排到 2026-11-04（剩 -28 天），補 18 集可回到 14 天
- ⚠️ 庫存：台灣山與海 只排到 2026-12-09（剩 7 天），補 14 集可回到 14 天 🆕
- ❌ IG 失敗：untold-1125-ep28-c（untold.trip0，2026-11-25 17:00）— media_publish: Fatal -1 2207085 一般內部錯誤 發生內部伺服器錯誤，請稍後再試。
- ❌ IG 逾時：untold-1125-ep28-r（untold.trip0，2026-11-25 21:00）— 超過 3 小時沒發（11-26 01:02 檢查），沒有自動補發
- ❌ IG 失敗：perfume-b01-t（perfume101tw，2026-12-01 12:15）— 12-01 12:15 第 1 次失敗：media: Application does not have permission for this action 10 2207081 🆕
- ⏸️ Threads 卡住：untold-1201-ep34-c（untold.trip0）預定 2026-12-01 17:00，過了 6 小時還是「待發」→ 發文 workflow 可能停了 🆕
- ⏸️ Threads 卡住：drink-ep19-thc（drinkstory.tw）預定 2026-12-01 17:15，過了 6 小時還是「待發」→ 發文 workflow 可能停了 🆕
- ⏸️ Threads 卡住：jz-th-st-village-vanguard-1961-1（jazz101tw）預定 2026-12-01 16:30，過了 6 小時還是「待發」→ 發文 workflow 可能停了 🆕
- 🔑 IG 帳號對不上：lovestreettaipei：找不到（粉專沒綁這個 IG 或權杖沒勾它） 🆕
- 🛑 Actions 失敗：網站部署（Pages，精簡包）（2026-12-01 02:23 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46560675656 🆕
- 🛑 Actions 失敗：網站部署（Pages，精簡包）（2026-12-01 01:32 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46554127857 🆕
- 🛑 Actions 失敗：網站部署（Pages，精簡包）（2026-11-30 17:12 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46470594040 🆕
- 🛑 Actions 失敗：Reel 渲染（手動，試作）（2026-11-30 16:20 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46460693531 🆕
- 🛑 Actions 失敗：網站部署（Pages，精簡包）（2026-11-30 16:10 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46458882652 🆕
- 🛑 Actions 失敗：網站部署（Pages，精簡包）（2026-11-30 16:09 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46458509615 🆕

## 各頻道庫存

| | 頻道 | 排到 | 剩 | 補到 14 天要幾集 |
|---|---|---|---|---|
| 🔴 | 愛情說明書 | 2026-11-04 | -28 天 | 18 |
| ⚠️ | 台灣山與海 | 2026-12-09 | 7 天 | 14 |
| ✅ | 品牌的身世 | 2026-12-14 | 12 天 | 2 |
| ✅ | JimFrame 拍照這件事 | 2026-12-17 | 15 天 | — |
| ✅ | 藝術101 | 2027-01-19 | 48 天 | — |
| ✅ | 雙北週末地圖 | 2027-01-21 | 50 天 | — |
| ✅ | 社交舞101 | 2027-01-23 | 52 天 | — |
| ✅ | 觀光客沒說的事 | 2027-01-24 | 53 天 | — |
| ✅ | 香水101 | 2027-01-25 | 54 天 | — |
| ✅ | 讀完之後 | 2027-02-05 | 65 天 | — |
| ✅ | 甜點的身世 | 2027-02-10 | 70 天 | — |
| ✅ | 吉他故事101 | 2027-02-11 | 71 天 | — |
| ✅ | 爵士101 | 2027-02-13 | 73 天 | — |
| ✅ | 咖啡101 | 2027-03-07 | 95 天 | — |
| ✅ | 哲學101 | 2027-05-11 | 160 天 | — |

## 怎麼處理

- 庫存不足：用「Gemini 寫稿」workflow 出稿 → ElevenLabs 配音 → Antigravity 渲染排程（見 docs/自動駕駛手冊.md）
- 失敗／逾時：確認平台上沒有半成品 → 在佇列改時間 → 狀態改回「待發」
- 卡住：到 Actions 頁看 IG／Threads 發文 workflow 是不是被停用（60 天沒 commit 的 repo，排程會被 GitHub 自動停）
- 權杖：照 Drive SOP 06 換新權杖，整份覆蓋 GitHub Secret
