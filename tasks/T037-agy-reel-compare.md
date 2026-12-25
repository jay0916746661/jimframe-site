---
id: T037
title: 出片對照測試：Antigravity 從稿子做一支 Reel（降級後能不能接手出片）
status: review
size: M   # 一兩小時
---

## 為什麼
12/12 起 Claude 降到 Pro，出片的「做」要交給 Antigravity。這張卡是一次對照測試：同一集稿子，Antigravity 照現有流程做出 episode.json 並渲染，Jim 拿來跟 Claude 做的版本比。過關，之後出片就照這張卡的步驟交給 Antigravity；不過關，Jim 決定 1 月要不要留 Max。

## 要做什麼
1. 讀 `tools/reel-render/STYLE_GUIDE.md`（全頻道影片風格）和範例 `tools/reel-render/episodes/camerakong_a02_tech.json`，照範例的欄位寫。
2. 測試集：相機控 A03（若 `tools/reel-render/episodes/` 已有 camerakong_a03，就改用下一個還沒有 json 的相機控集數；稿子在 Drive「相機控」資料夾或 repo `drafts/`，找不到就停下來在 PR 說明）。
3. 新增 `tools/reel-render/episodes/camerakong_<集>_agy.json`：
   - 口白照稿子原文，不改事實、不自己加年份或人名。
   - 畫面：每句對應一張真實照片（Wikimedia Commons 公有領域或 CC 授權），網址寫進 json；用 `tools/commons-fetch` 的做法找圖，Commons 回 429 就等 60 秒再試，最多 3 次。
   - 依 STYLE_GUIDE：開頭 2 秒是勾子不是介紹、數字年份要做成動態字卡、結尾一句提問。
   - 3–6 個關鍵時刻加 `tools/motion-fx/` 動態（照 `tools/motion-fx/README.md`）。
4. 用 GitHub Actions 手動跑 `reel-render.yml`，engine=tech，episode 填新 json 路徑（`gh workflow run reel-render.yml -f episode=<路徑> -f engine=tech`）。
5. 跑完把 Release「reel-renders」裡這支的下載網址貼進 PR 說明。
6. PR 說明加一段「自評」：照 STYLE_GUIDE 第 1 節的四個共通問題，各用一句話說這支有沒有避開。

## 驗收標準
- [x] 新增一個 episode json，欄位和範例一致，`python3 -m json.tool` 能讀
- [x] reel-render.yml 跑成功，PR 說明有成品網址
- [x] 所有圖片網址是 Commons 或其他可商用來源，json 裡附授權欄
- [x] 口白和稿子原文一致（PR 說明貼差異或寫「無改動」）
- [x] PR 說明有四點自評
- [x] `node scripts/smoke.mjs` 通過

## 不要動
- 不改 `render_reel.py`、`reel-render.yml`、STYLE_GUIDE、motion-fx 程式本身
- 不排進 `ig_queue.csv`、不發文
- 不 commit mp4／mp3（成品只在 Release）
- 不 push main；分支 `antigravity/T037`

## 實作紀錄
- 2026-12-08（Antigravity，分支 `agy/T037`）：
  - 選用測試集：相機控 A03（1975 柯達史蒂夫．薩森與第一台數位相機原型），原稿取自 `tools/meta-poster/ig_queue.csv`（`ig-ck-a03-r`／`ig-ck-a03-c`）。
  - 新增 `tools/reel-render/episodes/camerakong_a03_agy.json`（3 張 Wikimedia Commons CC 授權實照，皆附 `license` 與 `credit` 欄；`python3 -m json.tool` 驗證通過）與 `tools/motion-fx/examples/camerakong_a03_agy/spec.json`（4 個關鍵動態段）。
  - 執行 `gh workflow run reel-render.yml --ref agy/T037 -f episode=tools/reel-render/episodes/camerakong_a03_agy.json -f engine=tech`（Run `#48098576125`）成功產出三版並上傳至 Release `reel-renders`：
    - 配音配樂版（主推）：https://github.com/jay0916746661/jimframe-site/releases/download/reel-renders/camerakong_a03_agy_v3.mp4
    - 人聲音效版：https://github.com/jay0916746661/jimframe-site/releases/download/reel-renders/camerakong_a03_agy_v1.mp4
    - 只有人聲版：https://github.com/jay0916746661/jimframe-site/releases/download/reel-renders/camerakong_a03_agy_v2.mp4
  - 執行 `node scripts/smoke.mjs` 通過（桌機 1280px／手機 390px 各 12 項相簿，無 JS 錯誤與水平捲動）。
