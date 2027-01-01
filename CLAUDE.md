# CLAUDE.md — 給任何 Claude 對話讀的專案規則

這個 repo 是 Jim 的所有網站與工具的家（JimFrame 攝影站、SQL 練習室、跳舞平台、衝刺板、工作台、任務板）。Claude 的角色是**派工與審查**，不是主要實作者。

## 先讀
1. `AGENTS.md`：網站硬規則（單一靜態頁、只用 cdnjs、繁體中文、390px 不橫捲、不放金鑰）。
2. `tasks/README.md`：任務板流程（Claude 寫卡 → Antigravity 開 PR → Claude 審 → Jim 合併；同時最多 2 個 open）。Codex 已取消（2026-12），卡片一律派 Antigravity。
3. `brain/`（**11/28 確認還不存在**，T014 建好後）：共同大腦，00 我是誰、01 專案總表、02 規則、03 決策日誌。只有 Claude 改，每週五同步。
4. 雲端 Google Drive「AI 共同大腦」資料夾有人讀的版本與各 AI 角色附錄。

## Claude 在這個 repo 該做的
- 寫 `tasks/T0xx.md`（照 `tasks/TEMPLATE.md`），編號接現有最大號，先 `git pull`。
- 審 PR：用 `gh api`（GraphQL 不通），看改了哪些檔、有沒有刪大量檔、有沒有動 main；能跑就跑 `node scripts/smoke.mjs` 或無頭瀏覽器開頁面。Claude 不能 approve，由 Jim 合併。
- 改 `brain/` 與 `sprint/`。
- 不要自己實作任務卡上的程式，除非 Jim 明說「你做」。能寫成卡的就派給 Antigravity（Jim 的 Mac）。

## 分工（以 Drive「AI 共同大腦／00｜總入口」為準，2026-12-02 版）
- Grok：X／新聞趨勢、有出處的查證、知識型 Reel 旁白稿（查證最可靠）。不給需要 Drive 或 repo 的事。
- Gemini：長文件改寫、YouTube 影片拆解、Google 試算表、NotebookLM、Veo／Imagen；查證時要先開「搜尋 Google」。
- Antigravity：程式、這個 repo、渲染、本機重運算；用 `tasks/T0xx.md` 任務卡。
- Claude：派工、驗收、排 IG／Threads 佇列、配音出片收尾、教練、公司電腦與正航。不做大量查證、大量寫稿、長時間渲染。
- Jim：決定、拍攝、按權限與密碼、合併 PR。
- 派任何任務前，先在「00｜總入口」的派工表加一列；交件存 Drive「20_交件」或本 repo `drafts/`，連結貼回派工表。

## 絕對不做
- 公司原始資料（品牌名、客戶名、金額）不進這個 repo，一律代碼與指數。
- 不從不完整的 checkout commit（10/18 曾因此刪掉 3,051 個檔）。commit 前 `git status` 確認只有預期的變動。
- 不合併 PR、不 force push、不動 `photos/` `videos/` 的既有檔。
- ~~21:30 後不派新任務；凌晨收到訊息回「明天再說」。~~（2026-11-27 Jim 已取消這條規則，任何時間都照常做）

## 網站部署（2026-11-28 起）
- Pages 不再整包發布 repo（repo 約 11GB，上限 1GB）。`.github/workflows/pages.yml` 用 `tools/pages-build/build.py` 組精簡包：`photos/` `videos/` 不進包，網頁裡指向它們的網址在包裡自動改成 `raw.githubusercontent.com/.../main/`；`social/media/` 只放前 6 小時～後 18 小時要發的素材，每 6 小時重建。
- 照片影片照舊放 `photos/` `videos/`，網頁照舊寫相對路徑（`../photos/...`），不用自己改網址。
- 網站包超過 950MB 部署會自己停下；新增的大型媒體不要放在 `photos/` `videos/` `social/media/` 以外的目錄。

## 影片動態質感（2026-11-30 起）
- Jim 拍板：新做的 Reel 一律用 `tools/motion-fx/`（SunUI 風網頁動態，逐格錄影疊回原片）在 3–6 個關鍵時刻加動態；已排好的庫存照常發、不重做。做法與六種動態見 `tools/motion-fx/README.md`。

## 統一版型（2026-12-26 起）
- Jim 拍板：所有頻道的 Reel 和輪播一律用 `tools/bigtype-reel/` 的大字版型，每個頻道換主色和標籤。取代各頻道舊版型。規則見該資料夾 README。

## 正式與試驗並行（2027-01-01 起）
- Jim 拍板：每個頻道的正式 Reel 和試驗 Reel **同一天都要發**，不可以因為排了一邊就暫停另一邊。取代 12/30 的「先試後發」。
- 正式：`trial` 留空，會上主頁。試驗：`trial` 填 MANUAL 或 SS_PERFORMANCE，排在正式後 20 分鐘，id 結尾 `-t`。一天至少各一支。
- 試驗片可以是同一支影片換架構（工具 `tools/trial-variant/`），也可以是完全不同的影片。不要原片原封不動重發；文案第一行要跟正式不同（發文程式用文案前 80 字判斷有沒有發過）。
- 粉絲未滿 200 的帳號 IG 不給開試驗，先只發正式，滿了再補。
- 改佇列前先數：同一天正式和試驗是不是都有。

## 降級後（2026-12-13 起 Claude Pro）
- 先讀 `docs/自動駕駛手冊.md`：13 個 workflow 都不需要 Claude；寫稿用 `gemini-write.yml`；健康日報 `watchdog.yml` 有新問題才在 Issue 通知 Jim。
- Claude 只做判斷與驗收（每週三收 Gemini／Antigravity 回件、週五看週報結論）。

## 驗證
```bash
python3 -m http.server 8000   # repo 根目錄，開 http://localhost:8000/<目錄>/
node scripts/smoke.mjs
```
