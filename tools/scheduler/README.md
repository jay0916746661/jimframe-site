# 社群發文排程器（tools/scheduler）

把 `social/inbox/` 裡各頻道做好的輪播／Reel 自動排進 IG 與 Threads 佇列、發後清理舊素材，並輸出狀態報告到 `social/status/latest.md`。

不需要任何 API token，也不會直接發文（實際發文仍由 GitHub Actions 執行 `ig_publish.py` 與 `poster.py`）。

---

## 1. 收件匣格式（`social/inbox/`）

每集放一個資料夾：`social/inbox/<帳號>/<集數id>/`

```text
social/inbox/
└── coffeestory101/
    └── coffee-ep49/
        ├── post.json            # 必填
        ├── reel.mp4             # 可選（超過 25MB 會自動用 ffmpeg -crf 22 重壓；<= 25MB 原檔搬移）
        ├── carousel_01.jpg      # 可選（支援 .jpg/.jpeg/.png，照檔名排序，Threads 最多取前 20 張）
        └── carousel_02.jpg
```

`post.json` 範例：

```json
{
  "id": "coffee-ep49",
  "title": "標題",
  "caption": "IG 長文案",
  "threads_text": "Threads 文（500 字內）",
  "topic_tag": "咖啡",
  "order": 49,
  "not_before": "2026-11-10"
}
```

- `id`：集數 ID（省略時以資料夾名代替）。
- `order`：同帳號多集同時進收件匣時的排程先後順序（數字小的先排）。
- `not_before`（可選）：`YYYY-MM-DD`，最早哪一天才能排。

---

## 2. 時段設定（`tools/scheduler/slots.csv`）

欄位：`account,media_dir,days,slot1_carousel,slot1_reel,slot2_carousel,slot2_reel`

- `media_dir`：素材搬進 `social/media/<media_dir>/` 的子資料夾名稱。
- `days`：`daily` 或逗號分隔星期（例如 `"mon,wed,fri"`）。
- `slot1_*` / `slot2_*`：有填幾組就是一天最多排幾集；輪播與 Reel 可填同一個時間。
- 排程規則：
  - 從該帳號佇列中最後一個「待發」時段之後（且不早於明天、不早於 `not_before`）找下一個空 slot。
  - 一天兩集的帳號（`coffeestory101`、`untold.trip0`、`jazz101tw`）依序佔用 slot 1 → slot 2，不會把兩集排進同一 slot。
  - IG 同一個時間點跨帳號超過 4 則時，自動往後挪 5 分鐘（IG 發文程式每次最多發 4 則）。
  - Threads 發文時間一律為對應 IG 時間 `+ 30 分鐘`。
  - Threads Reel 的 `image_url` 直接放 mp4 的 GitHub Pages 網址，不使用 `igvideo:today`。
  - ID 規則：`<集數id>-c`（IG 輪播）、`<集數id>-r`（IG Reel）、`<集數id>-t`（Threads 輪播）、`<集數id>-tv`（Threads Reel）；已存在的 ID 不會重複寫入。
  - 寫入 CSV 一律以 `csv.QUOTE_ALL`、UTF-8 附加在檔尾，不改動既有的舊列。

---

## 3. 三個常用指令

### ① 排程（收件匣 → 佇列）

```bash
# 先預覽（預設 --dry-run，不改任何檔）
python3 tools/scheduler/schedule.py

# 確認無誤後套用（搬素材、寫兩個佇列、刪收件匣、更新 social/status/latest.md）
python3 tools/scheduler/schedule.py --apply
```

### ② 發後清理（刪除已發超過 7 天的舊素材）

```bash
# 先預覽（預設 --dry-run，不刪檔）
python3 tools/scheduler/cleanup.py

# 確認無誤後刪除（只刪「所有引用列皆為已發且超過 7 天」的檔；待發/失敗/逾時/孤兒檔都不刪）
python3 tools/scheduler/cleanup.py --apply
```

### ③ 檢查各頻道庫存水位

```bash
python3 tools/stock/stock.py
```

---

## 4. 在副本上安全測試

`schedule.py` 與 `cleanup.py` 都支援路徑參數覆寫（`--ig-queue`、`--threads-queue`、`--fb-queue`、`--inbox`、`--media-dir`、`--status-file`、`--slots`），開發或驗收時可先複製佇列到暫存目錄再跑 `--apply`，不要直接拿假資料改真正的佇列檔。
