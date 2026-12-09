# 爵士101｜S2 拼貼雜誌風試做（2026-12-09：EP60 鼓手偷懶的真相）

風格：video-style-library 的 S2，程式複製自 `../s2-art101/collage_common.py`（照片改讀本資料夾 `ph/`；找不到系統 Google 字型時讀 `GF_DIR`，字型從 github.com/google/fonts 的 ofl/ 抓 Anton、Archivo Black、Bitter、Gelasio、Cardo、Anonymous Pro）。

- 配音沿用原片（jz40 `mp3/EP60.mp3`），T＝`al.json` 每句起點減 0.25 秒，DUR 44.27。
- 10 頁：勒索信英文大標＋中文副標；8 張 Commons 照片（Kenny Clarke 1971／1964、銅鈸、大鼓踏板、7 件式鼓組、Sid Catlett 1947、Monk 在 Minton's 1947、Minton's 現址）。
- 自己畫的示意：節奏格（銅鈸／大鼓 8 格、跟著亮）、「重 vs 輕」方塊與流動線、炸彈。
- 渲染：12 fps 逐格，`python3 ep60_s2.py a b /dev/stdout | ffmpeg -r 12 …`，兩段並行，concat 後轉 30 fps。
- 聲音：`sfx_ep60_s2.py`（函式沿用 s2-art101）；配樂用 jazz101 `audio.py` 的 bebop；都 loudnorm -14。
- 檔案大小：S2 網點＋抖動難壓縮，CRF 22 約 18.7MB。
