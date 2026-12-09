---
id: T042
title: 出片程式支援 Veo 影片片段（換掉文字卡／示意照片）
status: open
size: M
owner: Antigravity
---

## 為什麼
Jim 在 Gemini 生了很多 Veo 片段（Drive「AI 共同大腦/20_Gemini交件/veo影片」，檔名代號 L-xxx、M-xxx、V001…），但 `tools/reel-render/` 的集數 JSON 目前只有 `photo`、`word`、`q`、`cmp` 等場景，放不進影片。做完之後，任何一集只要把某句的 `v` 改成影片就能用 Veo。

## 要做什麼
1. 在 `tools/reel-render/` 的渲染流程加新場景型別 `["veo", "<檔名或代號>", "<說明>"]`：
   - 從 repo 外的資料夾讀影片（路徑用環境變數 `VEO_DIR`，預設 Mac 的 Drive 同步路徑 `.../20_Gemini交件/veo影片`；GitHub Actions 上可改為從 Release 下載），找不到檔就退回原本的 word 卡並在 log 警告，不要中斷整集。
   - 9:16 滿版、裁掉右下角浮水印區、只取該句長度（不夠就放慢或定格）、靜音或 -12dB 墊底。
   - 左上角加小字「AI 動畫示意（Gemini Veo）」，規則見 `docs/video-styles/`。
2. 寫一份 `tools/reel-render/VEO.md`：怎麼把某一句換成 Veo（一行範例）。
3. 用 `tools/reel-render/episodes/collab/collab_coffee_jazz.json` 做示範：第 3、4、5 句改成 veo（代號 V001–V003），渲一支示範片放 Drive「20_Gemini交件/antigravity/T042/」。影片還沒生就用退回機制驗證，照樣交片。

## 驗收標準
- [ ] 沒有 Veo 檔時整集照常產出（退回 word 卡）
- [ ] 有檔時正確裁切、對時、有「AI 動畫示意」標示
- [ ] 舊集數 JSON 不改也能照舊渲染
- [ ] PR 沒有 mp4／mp3，說明最後有 `## 產出`

## 不要動
- 佇列 csv、`photos/` `videos/`、現有發文 workflow
