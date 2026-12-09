# S1 紙卡故事動畫模板（`tools/reel-render/s1_paper/`）

把 `drafts/s1-paper/` 的試驗片整理成可重用模板：雙人舞（`socialdance101`）先用，之後藝術101、爵士101 可直接換 `palette`、`tag`、`channel` 與集數 JSON 沿用。

## 檔案結構

- `scenes.py`：9 個可重用場景零件（含 8 個標準零件＋1 個 `drum_beat`），統一介面 `fn(lt, params, ctx) -> RGBA(1080×1920)`。
- `sfx.py`：沿用試驗片 numpy 合成法（whoosh、thud、pop、tick、snare、clap），依場景類型與起點秒數自動排音效。
- `render.py`：讀集數 JSON 渲染 1080×1920、30fps、CRF 20、最高 5 Mbps MP4；支援 `--start` / `--end` 分段並行與 `--screenshots` 驗收截圖。
- `fetch_photos.py`：依 Wikimedia Commons API 規範抓圖（帶說明 User-Agent、間隔 ≥ 4 秒、429 依 `Retry-After` 最多重試 3 次、壓縮至 < 1MB）。
- `photos/`：本機照片庫（只放已確認授權且 < 1MB 的 JPG）。

## 場景零件清單（`scenes.py`）

| `type` | 說明 | 常用 `params` |
|---|---|---|
| `stamp_title` | 標題大字蓋章（`slam` 砸字或 `stamp` 印章＋紙屑） | `bg`, `circle`, `mode`, `title`, `sub`, `stamp`, `confetti` |
| `photo_card` | 紙卡照片掉入（左滑或上掉，可配大標副標或數字計數器） | `bg`, `circle`, `photo`, `enter`, `angle`, `card_height`, `title`, `sub`, `count_to`, `count_prefix` |
| `number_roll` | 年份＋日期數字滾動 | `bg`, `circle`, `year_from`, `year_to`, `month`, `day_from`, `day_to`, `sub` |
| `vs_cards` | 兩張卡 VS 對決 | `bg`, `circle`, `left`, `right_top`, `right_mid`, `right_sub` |
| `crowd_dots` | 圓點人群湧入場館紙卡 | `bg`, `circle`, `box_label`, `title`, `sub` |
| `strike_pulse` | 上方紙卡斜線劃掉＋下方脈動圓圈 | `bg`, `strike_text`, `pulse_text` |
| `question_cta` | 問題頁＋選項膠囊＋帳號 | `bg`, `circle`, `symbol`, `options`, `handle` |
| `big_word` | 單字大標加小字（支援紙卡模式） | `bg`, `circle`, `word`, `caption`, `sub`, `card` |
| `drum_beat` | 鼓組節拍（為 Savoy 鼓手場保留） | `bg`, `circle`, `title`, `sub` |

## 安全區規範（1080×1920）

- 頂部 230px（`y < 230`）：僅放頂欄 chrome（`y=104..150`）與照片授權標註（`y=166`），不放主視覺元素。
- 底部 480px（`y > 1440`）：不放主視覺元素；雙語字幕固定在 `y ≈ 1405`。
- 右側 230px（`x > 850`）：不放重要文字、卡片核心或按鈕膠囊。

## 本機用法

```bash
# 1. 驗證 JSON
python3 -m json.tool tools/reel-render/episodes/socialdance101/b2_05_savoy-battle-1937.json > /dev/null

# 2. 兩核心平行渲染整支影片
python3 tools/reel-render/s1_paper/render.py \
  tools/reel-render/episodes/socialdance101/b2_05_savoy-battle-1937.json \
  --out /tmp/b2_05_s1.mp4 --workers 2

# 3. 輸出各場景截圖＋安全區參考線
python3 tools/reel-render/s1_paper/render.py \
  tools/reel-render/episodes/socialdance101/b2_05_savoy-battle-1937.json \
  --screenshots /tmp/b2_05_shots --safe-overlay
```

## GitHub Actions 用法

手動觸發 `.github/workflows/s1-render.yml`，輸入 `episode` 路徑（例如 `tools/reel-render/episodes/socialdance101/b2_08_frankie.json`），runner 會以 2 核心平行渲染兩段、串接混音，並上傳成品至 Release `reel-renders`。
