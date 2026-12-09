---
id: T034
title: 咖啡101 45 集＋爵士101 27 集渲染（已配音、只差成片）
status: open
size: L   # 約 6–7 小時實際時間（估算）
owner: Antigravity
runner: local
---

## 為什麼
咖啡101 的 YouTube 停在 11/18、爵士101 停在 11/16。72 集已經配好音，只差做成影片。原本派給「Mac 上 ORCA 裡的 Claude Code」，但 Jim 不會用 ORCA，改由 Antigravity 在 Jim 的 Mac 上做。**這件排在所有卡片最前面。**

## 要做什麼
完整規格在同資料夾的 `tasks/T034-render-dispatch-coffee-jazz.md`（原派工單，Jim 2026-12-05 08:04 已授權「已配音的可以做，今天開渲」）。照它做，只改下面幾點：
- 原單寫「Claude Code」的地方，都由你（Antigravity）來做。建議用 Antigravity 裡的 **Claude 模型**跑這件（那包額度目前沒用）。
- 分支改成 `antigravity/T034-render-coffee-jazz`，其餘規則（只渲染、不上傳、不改佇列與總表、不合併、mp4／mp3 不進 git）完全照原單。
- 輸入檔（2026-12-09 更新）：Mac 有 Google Drive 桌面版，直接從 `~/Library/CloudStorage/GoogleDrive-jay0916746661@gmail.com/我的雲端硬碟/` 底下找到兩個配音資料夾與素材包，複製到 `~/render-coffee-jazz/in/`（找不到才停下來問 Jim）。原寫法：Jim 會先把 Drive 的兩個配音資料夾和「渲染素材包_口白稿與清單_咖啡爵士_20261205.zip」下載到 `~/render-coffee-jazz/in/`。如果還沒放，先停下來請 Jim 放，不要自己找替代檔。
- **Mac 硬碟空間很少（12/4 量到只剩約 6GB）**：開工前先 `df -h` 回報剩多少；低於 5GB 就停下來請 Jim 清空間。暫存的逐格截圖每集做完就刪，只留 mp4。
- 先做試片（咖啡 EP173、爵士 EP188），照 AGENTS.md 規則 2 把試片與樣張放到 Drive「20_Gemini交件/antigravity/T034/」回報，Jim 說可以再批次做。成片一律放 Drive 這個資料夾。

## 試片審查（Claude，2026-12-09 15:55）
- 兩支試片整體可用：口白對齊、版面乾淨、沒有上傳或改佇列。
- **必改（批次前）**：爵士 EP188 第 6 張「TEMPO UP! 190 BPM」的 190 是口白沒講的數字，拿掉數字只留「TEMPO UP!」。之後所有集數：**畫面上的數字、年份、人名、店名只能來自該集口白或口白稿**，沒講的不要自己補。
- 咖啡 EP173 第 6、7 張下方中文字幕顏色很淡（灰在米色上），確認成片裡淡入後是否清楚；不清楚就加深到跟其他張一樣。
- 等 Jim 回「可以」再批次；Jim 回覆會寫在這段下面。

## 回件格式（缺一項會退件）
1. 產出：分支名＋Draft PR 連結＋成片資料夾位置＋`產出/渲染進度.md`
2. 出處：用到的工具與模型下載網址（官方來源）
3. 步驟：實際做了哪幾步（3–6 行）
4. 沒做到的：卡關的集數與原因

## 實作紀錄
（Antigravity 完成後填寫）
