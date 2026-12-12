# S7 復古海報印刷模板（Vintage Poster / Risograph）

依 `docs/video-styles/SKILL.md` 與 `docs/video-styles/07-vintage-poster-print.md` 實作的純 S7 渲染模板。

## 設計規格
- **一集只用 S7**：不混 S1 紙卡／書寫體、不混 S2 剪報／膠帶。
- **照片處理**：照片轉灰階 → 區塊平滑 → posterize 拆 2–3 色油墨色版，以 multiply（色彩相乘）疊印在米色紙底上，各版帶 3–6 px 錯版位移與 3 幀循環油墨顆粒；不留原色、無漸層、無光暈。
- **字體**：Art Deco 展示字（`BebasNeue-Regular.ttf`、`PoiretOne-Regular.ttf`、`Limelight-Regular.ttf`，皆為 Google Fonts OFL 授權）＋本機 `Noto Serif CJK TC` 宋體大標與 `Noto Sans CJK TC` 字幕。
- **轉場**：`plate_print_reveal` 支援「色版 0.6 秒逐層印上來」（滾筒由上往下刷印帶網點邊緣，或全版網點填滿）＋標題字距展開＋色版微幅呼吸錯位。
- **字幕**：海報下緣同色帶雙語字幕（同一組油墨色＋米白紙色）。

## 內建 3 組油墨配色（`PALETTES`）
- **A**：Riso 螢光粉 `#FF48B0` ＋ 藍 `#0078BF`（紙底 `#F3EBDC`）
- **B**：年代感深綠 `#1E4D3B` ＋ 芥末黃 `#D9A438` ＋ 磚紅 `#B8432E`（紙底 `#F2E8D5`）
- **C**：海軍藍 `#1B365D` ＋ 暖橘 `#E86A2C` ＋ 米白 `#F5EFE2`

## 使用方式
```bash
# 產出 3 張 1080x1920 挑色靜態海報 + 0.6s 逐層印上來轉場驗證圖
python3 tools/video-styles/vintage-poster/render_tamsui_pick3.py --transition-check
```

選定配色後，呼叫 `S7PosterRenderer(palette_key="A"|"B"|"C").render_video(...)` 即可直接產出 1080×1920 30fps MP4（CRF 20、最高 5 Mbps）。

## 素材授權
- `assets/tamsui_station.jpg`：Cheng-en Cheng, *MRT Tamsui Station 20070709*, CC BY-SA 2.0, Wikimedia Commons（https://commons.wikimedia.org/wiki/File:MRT_Tamsui_Station_20070709.jpg）
- `fonts/*.ttf`：Google Fonts（OFL 1.1）
