# 個人攝影專用 S1 Trial Reels 快速產片（A / B / C 三版）

透過 `build_abc.py` 呼叫 `drafts/s1-paper/video_card.py` 與 S1 紙卡引擎（`reference_b2_05_render.py`），吃進一份 JSON 設定檔（同一段實拍 `.mp4` 或照片素材＋A / B / C 三版 20 秒內 4 幕腳本與配音），一次產出三支高畫質 9:16 Trial Reels。

## 鎖定輸出規格（抗 IG 二壓）
- 視訊：`1080x1920`、`30fps`、`libx264 -preset slow -crf 18 -maxrate 8M -bufsize 16M -pix_fmt yuv420p`
- 音訊：`48kHz AAC 192k`、`loudnorm=I=-14:TP=-2.0:LRA=11`
- 字幕：中文字幕寬度預設 `860px`（避開 IG 右側按鈕）

## 快速指令
```bash
# 1. 檢查設定檔與環境（不渲染）
python3 drafts/s1-photo-trial/build_abc.py drafts/s1-photo-trial/sample_nyt_ps2027.json --dry-run

# 2. 1 秒煙霧測試（無實拍檔時可加 --synthetic-media 產生測試素材）
python3 drafts/s1-photo-trial/build_abc.py drafts/s1-photo-trial/sample_nyt_ps2027.json --smoke 1.0 --synthetic-media

# 3. 正式批次產出 A / B / C 三支
python3 drafts/s1-photo-trial/build_abc.py drafts/s1-photo-trial/sample_nyt_ps2027.json
```

## 備註
- `media.type` 支援 `"video"`（`.mp4`/`.mov`）與 `"photo"`（`.jpg`/`.png`/`.webp`），也可在單一 `scene` 內覆寫 `media` 或設 `"show_media": false`。
- 成片 `.mp4` 不 commit 進 repo，建議另存至 Google Drive 交件區。
