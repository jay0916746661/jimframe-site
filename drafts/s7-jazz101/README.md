# 爵士101｜S7 復古海報印刷版（2026-12-12 第一支：聖誕到跨年 3 個地方）

風格：video-style-library `styles/07-vintage-poster-print.md`（S7），一集只用 S7。題型：試驗 A 在地清單（複製 jazz-c02-v2-t）。
- 油墨：螢光粉 #FF48B0＋藍 #0078BF，米色紙底；插圖全部程式畫（小號、音樂廳、聖誕樹＋琴鍵、101＋煙火、紙飛機），不用照片。
- 配音：GitHub ElevenLabs eleven_v4（run 48983175551），26.5 秒；對時用 faster-whisper small。
- 配樂：`tools/video-engine/jazz101/audio.py` swing_band 152bpm＋雪橇鈴＋鋼片琴；音效：印刷壓印、紙張、煙火、倒數滴答。
- 出片：`python3 jz_s7.py still 1.5,9,15,22 sheet.jpg` 看縮圖；`render.sh` 兩段並行；`mix.py` 出兩版，再 loudnorm I=-14 TP=-2。
- 出處：OPENTIX《2026臺北爵士大樂隊聖誕音樂會》12/23 國家音樂廳；台北藍調官網 12/24 21:00 聖誕特演、12/31 21:40 跨年場。
