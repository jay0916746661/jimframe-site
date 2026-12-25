# 在集數裡用 Veo 影片片段

科技圖卡引擎（`tech/render_tech.py`）支援場景型別 `veo`。把某句的 `v` 改成：

```json
"v": ["veo", "V001", "買不起", "Records cost too much"]
```

格式：`["veo", "<檔名或代號>", "<說明>", "<英文小標（選填）>"]`

## 找檔規則
- 資料夾：環境變數 `VEO_DIR`；沒設就用 Mac 的 Drive 同步路徑 `~/Library/CloudStorage/GoogleDrive-*/*/AI 共同大腦/20_Gemini交件/veo影片`。
- 代號比對：完整檔名 → 檔名（不含副檔名）等於代號 → 檔名以代號開頭（`V001` 會找到 `V001_咖啡.mp4`），不分大小寫。
- GitHub Actions 上：把影片放進 Release 下載到某個資料夾，再設 `VEO_DIR` 指過去即可。

## 找不到檔就退回
找不到檔、檔壞掉、ffmpeg 失敗，都只在 log 印 `⚠️ …退回 word 卡`，該句改成 `["word", "<說明>", "<英文小標>"]`，整集照常出片。

## 畫面處理
- 裁掉右下角浮水印區（右 6%、下 10%），置中裁成 9:16 滿版。
- 只取該句長度（多的截掉）；影片較短就放慢（最慢 0.6 倍），還不夠就定格最後一格。
- 靜音（不混入 Veo 原聲），照常有旁白、配樂與換場音效。
- 左上角固定小字「AI 動畫示意（Gemini Veo）」。上下加淡漆黑漸層讓標示與字幕看得清楚。

## 試跑
```bash
VEO_DIR=/path/to/veo python3 tools/reel-render/tech/render_tech.py episode.json --outdir out --preview 5,15
```
