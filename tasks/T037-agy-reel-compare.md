---
id: T037
title: 出片對照測試：Antigravity 從稿子做一支 Reel（降級後能不能接手出片）
status: backlog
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
- [ ] 新增一個 episode json，欄位和範例一致，`python3 -m json.tool` 能讀
- [ ] reel-render.yml 跑成功，PR 說明有成品網址
- [ ] 所有圖片網址是 Commons 或其他可商用來源，json 裡附授權欄
- [ ] 口白和稿子原文一致（PR 說明貼差異或寫「無改動」）
- [ ] PR 說明有四點自評
- [ ] `node scripts/smoke.mjs` 通過

## 不要動
- 不改 `render_reel.py`、`reel-render.yml`、STYLE_GUIDE、motion-fx 程式本身
- 不排進 `ig_queue.csv`、不發文
- 不 commit mp4／mp3（成品只在 Release）
- 不 push main；分支 `antigravity/T037`

## 實作紀錄
（Antigravity 完成後填寫）
