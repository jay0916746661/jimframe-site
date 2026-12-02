# 系統健康日報 2026-12-03 05:32（台北）

這份每天自動更新（watchdog.yml）。🚨 有「新」問題時才會在 GitHub Issue〈🚨 系統需要處理〉通知你。

## 現在的問題（16 件，其中 13 件是新的）

- 🔴 庫存：愛情說明書 只排到 2026-11-04（剩 -29 天），補 19 集可回到 14 天
- ⚠️ 庫存：台灣山與海 只排到 2026-12-12（剩 9 天），補 10 集可回到 14 天
- ❌ IG 失敗：perfume-b01-t（perfume101tw，2026-12-01 12:15）— 12-01 12:15 第 1 次失敗：media: Application does not have permission for this action 10 2207081
- ❌ IG 失敗：zhinv-01-c（zhinv.diary，2026-12-02 22:00）— 找不到這個 IG 帳號（讀到 2 組權杖：perfume101tw、jimframe；權杖實際對到：untold.rent、brand.origins.tw、flower.orig 🆕
- 🛑 Actions 失敗：Gemini 寫稿（手動）（2026-12-02 15:32 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46915777670 🆕
- 🛑 Actions 失敗：Gemini 寫稿（手動）（2026-12-02 13:22 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46890738609 🆕
- 🛑 Actions 失敗：網站部署（Pages，精簡包）（2026-12-02 12:24 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46880768785 🆕
- 🛑 Actions 失敗：網站部署（Pages，精簡包）（2026-12-02 11:53 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46875657771 🆕
- 🛑 Actions 失敗：網站部署（Pages，精簡包）（2026-12-02 10:54 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46865860868 🆕
- 🛑 Actions 失敗：網站部署（Pages，精簡包）（2026-12-02 09:21 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46850248439 🆕
- 🛑 Actions 失敗：網站部署（Pages，精簡包）（2026-12-02 09:14 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46848968767 🆕
- 🛑 Actions 失敗：Reel 渲染（手動，試作）（2026-12-02 08:59 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46846574165 🆕
- 🛑 Actions 失敗：yt-poster（2026-12-02 08:49 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46844885381 🆕
- 🛑 Actions 失敗：yt-poster（2026-12-02 04:20 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46809146213 🆕
- 🛑 Actions 失敗：網站部署（Pages，精簡包）（2026-12-02 01:56 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46791173115 🆕
- 🛑 Actions 失敗：網站部署（Pages，精簡包）（2026-12-02 01:38 UTC）https://github.com/jay0916746661/jimframe-site/actions/runs/46788813239 🆕

## 各頻道庫存

| | 頻道 | 排到 | 剩 | 補到 14 天要幾集 |
|---|---|---|---|---|
| 🔴 | 愛情說明書 | 2026-11-04 | -29 天 | 19 |
| ⚠️ | 台灣山與海 | 2026-12-12 | 9 天 | 10 |
| ✅ | 品牌的身世 | 2026-12-14 | 11 天 | 3 |
| ✅ | JimFrame 拍照這件事 | 2026-12-17 | 14 天 | — |
| ✅ | 藝術101 | 2027-01-19 | 47 天 | — |
| ✅ | 雙北週末地圖 | 2027-01-21 | 49 天 | — |
| ✅ | 社交舞101 | 2027-01-23 | 51 天 | — |
| ✅ | 觀光客沒說的事 | 2027-01-24 | 52 天 | — |
| ✅ | 香水101 | 2027-01-25 | 53 天 | — |
| ✅ | 讀完之後 | 2027-02-05 | 64 天 | — |
| ✅ | 甜點的身世 | 2027-02-10 | 69 天 | — |
| ✅ | 吉他故事101 | 2027-02-11 | 70 天 | — |
| ✅ | 爵士101 | 2027-02-13 | 72 天 | — |
| ✅ | 咖啡101 | 2027-03-07 | 94 天 | — |
| ✅ | 哲學101 | 2027-05-11 | 159 天 | — |

## 怎麼處理

- 庫存不足：用「Gemini 寫稿」workflow 出稿 → ElevenLabs 配音 → Antigravity 渲染排程（見 docs/自動駕駛手冊.md）
- 失敗／逾時：確認平台上沒有半成品 → 在佇列改時間 → 狀態改回「待發」
- 卡住：到 Actions 頁看 IG／Threads 發文 workflow 是不是被停用（60 天沒 commit 的 repo，排程會被 GitHub 自動停）
- 權杖：照 Drive SOP 06 換新權杖，整份覆蓋 GitHub Secret
