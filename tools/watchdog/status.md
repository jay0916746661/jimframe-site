# 系統健康日報 2026-11-30 16:16（台北）

這份每天自動更新（watchdog.yml）。🚨 有「新」問題時才會在 GitHub Issue〈🚨 系統需要處理〉通知你。

## 現在的問題（16 件，其中 10 件是新的）

- 🔴 庫存：愛情說明書 只排到 2026-11-04（剩 -26 天），補 18 集可回到 14 天
- ⚠️ 庫存：雙北週末地圖 只排到 2026-12-03（剩 3 天），補 7 集可回到 14 天
- ❌ IG 失敗：untold-1123-ep26-c（untold.trip0，2026-11-23 17:00）— media_publish: Fatal -1 2207085 一般內部錯誤 發生內部伺服器錯誤，請稍後再試。
- ❌ IG 失敗：untold-1124-ep27-c（untold.trip0，2026-11-24 17:00）— media_publish: Fatal -1 2207085 一般內部錯誤 發生內部伺服器錯誤，請稍後再試。
- ❌ IG 失敗：untold-1125-ep28-c（untold.trip0，2026-11-25 17:00）— media_publish: Fatal -1 2207085 一般內部錯誤 發生內部伺服器錯誤，請稍後再試。
- ❌ IG 逾時：untold-1125-ep28-r（untold.trip0，2026-11-25 21:00）— 超過 3 小時沒發（11-26 01:02 檢查），沒有自動補發
- 🛑 Actions 失敗：網站部署（Pages，精簡包）（2026-11-30 05:23 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46359221478 🆕
- 🛑 Actions 失敗：網站部署（Pages，精簡包）（2026-11-29 20:53 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46309024146 🆕
- 🛑 Actions 失敗：Reel 渲染（手動，試作）（2026-11-29 17:16 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46288675634 🆕
- 🛑 Actions 失敗：Reel 渲染（手動，試作）（2026-11-29 16:50 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46286235314 🆕
- 🛑 Actions 失敗：Reel 渲染（手動，試作）（2026-11-29 16:49 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46286119835 🆕
- 🛑 Actions 失敗：網站部署（Pages，精簡包）（2026-11-29 16:23 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46283749213 🆕
- 🛑 Actions 失敗：網站部署（Pages，精簡包）（2026-11-29 16:08 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46282296640 🆕
- 🛑 Actions 失敗：網站部署（Pages，精簡包）（2026-11-29 12:37 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46263239308 🆕
- 🛑 Actions 失敗：網站部署（Pages，精簡包）（2026-11-29 12:31 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46262707388 🆕
- 🛑 Actions 失敗：網站部署（Pages，精簡包）（2026-11-29 09:51 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46249483545 🆕

## 各頻道庫存

| | 頻道 | 排到 | 剩 | 補到 14 天要幾集 |
|---|---|---|---|---|
| 🔴 | 愛情說明書 | 2026-11-04 | -26 天 | 18 |
| ⚠️ | 雙北週末地圖 | 2026-12-03 | 3 天 | 7 |
| ✅ | 品牌的身世 | 2026-12-14 | 14 天 | — |
| ✅ | JimFrame 拍照這件事 | 2026-12-17 | 17 天 | — |
| ✅ | 藝術101 | 2026-12-21 | 21 天 | — |
| ✅ | 觀光客沒說的事 | 2027-01-04 | 35 天 | — |
| ✅ | 社交舞101 | 2027-01-07 | 38 天 | — |
| ✅ | 哲學101 | 2027-01-19 | 50 天 | — |
| ✅ | 香水101 | 2027-01-25 | 56 天 | — |
| ✅ | 讀完之後 | 2027-02-05 | 67 天 | — |
| ✅ | 甜點的身世 | 2027-02-10 | 72 天 | — |
| ✅ | 吉他故事101 | 2027-02-11 | 73 天 | — |
| ✅ | 爵士101 | 2027-02-13 | 75 天 | — |
| ✅ | 咖啡101 | 2027-03-07 | 97 天 | — |

## 怎麼處理

- 庫存不足：用「Gemini 寫稿」workflow 出稿 → ElevenLabs 配音 → Antigravity 渲染排程（見 docs/自動駕駛手冊.md）
- 失敗／逾時：確認平台上沒有半成品 → 在佇列改時間 → 狀態改回「待發」
- 卡住：到 Actions 頁看 IG／Threads 發文 workflow 是不是被停用（60 天沒 commit 的 repo，排程會被 GitHub 自動停）
- 權杖：照 Drive SOP 06 換新權杖，整份覆蓋 GitHub Secret
