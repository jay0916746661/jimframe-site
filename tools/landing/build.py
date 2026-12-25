#!/usr/bin/env python3
"""從 tools/meta-poster/ig_queue.csv 產生私訊整理頁（guitar101、untold、philosophy101）。

重跑結果完全一致（不含時間戳記），不修改 ig_queue.csv。
用法：python3 tools/landing/build.py
"""

from __future__ import annotations

import csv
import glob
import html
import os
import re
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
QUEUE_CSV = REPO_ROOT / "tools" / "meta-poster" / "ig_queue.csv"
INSIGHTS_GLOB = str(REPO_ROOT / "social" / "insights" / "ig_insights_*.csv")

SKIP_STATUSES = {"取消", "失敗", "逾時", "暫停"}

# 觀光客沒說的事：依貼文文案與 hashtag 出現的官方地名分組（僅對照原文出現的地名）
LOCATION_RULES: list[tuple[str, tuple[str, ...]]] = [
    ("日本", ("日本", "東京", "京都", "大阪", "沖繩", "宮古島", "北海道", "札幌", "二世谷", "奈良", "河口湖", "富士山", "鎌倉", "白川鄉", "合掌村")),
    ("印尼", ("印尼", "峇里島", "倉古", "天堂之門", "科摩多")),
    ("泰國", ("泰國", "曼谷", "清邁", "普吉島", "瑪雅灣", "皮皮島")),
    ("越南", ("越南", "會安", "河內", "富國島", "下龍灣", "峴港")),
    ("韓國", ("韓國", "首爾", "釜山", "濟州島")),
    ("西班牙", ("西班牙", "巴塞隆納", "馬約卡")),
    ("義大利", ("義大利", "羅馬", "米蘭")),
    ("法國", ("法國", "巴黎", "蒙馬特", "羅浮宮")),
    ("英國", ("英國", "倫敦", "諾丁丘")),
    ("美國", ("美國", "紐約", "夏威夷", "茂宜島")),
    ("台灣", ("台灣旅遊", "九份")),
    ("香港", ("香港", "尖沙咀", "重慶大廈")),
    ("新加坡", ("新加坡", "濱海灣", "魚尾獅")),
    ("菲律賓", ("菲律賓", "長灘島")),
    ("柬埔寨", ("柬埔寨", "吳哥窟", "暹粒")),
    ("馬爾地夫", ("馬爾地夫",)),
    ("尼泊爾", ("尼泊爾", "聖母峰")),
    ("奧地利", ("奧地利", "哈修塔特")),
    ("荷蘭", ("荷蘭", "阿姆斯特丹")),
    ("捷克", ("捷克", "布拉格")),
    ("希臘", ("希臘", "聖托里尼")),
    ("冰島", ("冰島", "藍湖溫泉")),
    ("克羅埃西亞", ("克羅埃西亞", "杜布羅夫尼克")),
    ("葡萄牙", ("葡萄牙", "里斯本")),
    ("挪威", ("挪威", "蓋倫格")),
    ("土耳其", ("土耳其", "卡帕多奇亞")),
    ("埃及", ("埃及", "吉薩", "金字塔")),
    ("秘魯", ("秘魯", "馬丘比丘")),
]

CHANNELS: list[dict[str, Any]] = [
    {
        "account": "theguitarstory101",
        "dir": "guitar101",
        "brand": "六弦101",
        "title": "名琴清單",
        "lead": "這是六弦101 的名琴與吉他故事整理清單，收錄頻道裡介紹過的經典吉他與冷知識。",
        "cta_text": "想看更多吉他故事與名琴介紹，歡迎追蹤 Instagram。",
        "grouped": False,
        "prefer_carousel_title": False,
    },
    {
        "account": "untold.trip0",
        "dir": "untold",
        "brand": "觀光客沒說的事",
        "title": "熱門景點清單",
        "lead": "這是觀光客沒說的事整理的熱門景點清單，依地點分組，出發前可以先看一眼。",
        "cta_text": "想看更多熱門景點背後的真實故事，歡迎追蹤 Instagram。",
        "grouped": True,
        "prefer_carousel_title": False,
    },
    {
        "account": "philosophy101.tw",
        "dir": "philosophy101",
        "brand": "哲學101",
        "title": "哲學家清單",
        "lead": "這是哲學101 的哲學與思想主題整理清單，收藏起來慢慢看。",
        "cta_text": "想看更多哲學家與思想故事，歡迎追蹤 Instagram。",
        "grouped": False,
        "prefer_carousel_title": True,
    },
]


def load_permalinks() -> dict[str, str]:
    """從 social/insights/ig_insights_*.csv 讀取 post_id -> Instagram permalink 對照表。"""
    permalinks: dict[str, str] = {}
    for path in sorted(glob.glob(INSIGHTS_GLOB)):
        with open(path, encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                pid = (row.get("id") or "").strip()
                link = (row.get("permalink") or "").strip()
                if pid and link:
                    permalinks[pid] = link
    return permalinks


def base_episode_id(row_id: str) -> str:
    return re.sub(r"-(r|c|reel|carousel|trial)(-retry)?$", "", row_id.strip())


def first_line(caption: str) -> str:
    for line in caption.splitlines():
        cleaned = line.strip()
        if cleaned:
            return cleaned
    return ""


def detect_location(caption: str) -> str:
    tags = " ".join(re.findall(r"#(\S+)", caption))
    for location, keywords in LOCATION_RULES:
        if any(kw in tags for kw in keywords):
            return location
    line1 = first_line(caption)
    for location, keywords in LOCATION_RULES:
        if any(kw in line1 for kw in keywords):
            return location
    return "其他"


def extract_items(
    rows: list[dict[str, str]],
    account: str,
    permalinks: dict[str, str],
    prefer_carousel_title: bool,
) -> list[dict[str, str]]:
    """取出單一帳號的有效貼文，依集數與標題去重，回傳確定順序的清單。"""
    episodes: dict[str, list[dict[str, str]]] = {}
    episode_order: list[str] = []

    for row in rows:
        if (row.get("account") or "").strip() != account:
            continue
        if (row.get("status") or "").strip() in SKIP_STATUSES:
            continue
        cap = (row.get("caption") or "").strip()
        if not cap:
            continue
        base = base_episode_id(row.get("id") or "")
        if not base:
            base = first_line(cap)
        if base not in episodes:
            episodes[base] = []
            episode_order.append(base)
        episodes[base].append(row)

    merged: list[dict[str, str]] = []
    seen_titles: dict[str, int] = {}

    for base in episode_order:
        group = episodes[base]

        # 標題：取第一行；若該頻道輪播版標題較精簡，優先取輪播第一行
        title_row = group[0]
        if prefer_carousel_title:
            for r in group:
                if (r.get("type") or "").strip() == "carousel":
                    title_row = r
                    break
        title = first_line(title_row.get("caption") or "")
        if not title:
            continue

        # IG 連結：優先取有對應 permalink 的 post_id，其次任意非空 post_id
        best_post_id = ""
        best_url = ""
        for r in group:
            pid = (r.get("post_id") or "").strip()
            if not pid:
                continue
            if pid in permalinks:
                best_post_id = pid
                best_url = permalinks[pid]
                break
            if not best_post_id:
                best_post_id = pid
                best_url = f"https://www.instagram.com/{account}/"

        # 合併文案用於地點偵測（僅看佇列原文）
        combined_caption = "\n".join((r.get("caption") or "") for r in group)
        location = detect_location(combined_caption)

        item = {
            "title": title,
            "post_id": best_post_id,
            "url": best_url,
            "location": location,
        }

        # 同標題（例如重排期）再合併一次，保留有 post_id / permalink 的版本
        if title in seen_titles:
            idx = seen_titles[title]
            existing = merged[idx]
            if not existing["post_id"] and item["post_id"]:
                merged[idx] = item
            elif (
                existing["post_id"]
                and existing["post_id"] not in permalinks
                and item["post_id"] in permalinks
            ):
                merged[idx] = item
            continue

        seen_titles[title] = len(merged)
        merged.append(item)

    # 已發布（有 IG 連結）排前面，其餘保持原佇列順序，確保結果完全可重複
    indexed = list(enumerate(merged))
    indexed.sort(key=lambda pair: (0 if pair[1]["post_id"] else 1, pair[0]))
    return [item for _, item in indexed]


def render_item_html(item: dict[str, str]) -> str:
    title_esc = html.escape(item["title"])
    if item["post_id"]:
        url_esc = html.escape(item["url"], quote=True)
        pid_esc = html.escape(item["post_id"], quote=True)
        return (
            f'      <li class="item" data-title="{title_esc}">\n'
            f'        <span class="item-title">{title_esc}</span>\n'
            f'        <a class="item-link" href="{url_esc}" data-post-id="{pid_esc}" '
            f'target="_blank" rel="noopener noreferrer">看 IG 貼文</a>\n'
            f"      </li>"
        )
    return (
        f'      <li class="item" data-title="{title_esc}">\n'
        f'        <span class="item-title">{title_esc}</span>\n'
        f'        <span class="item-badge">即將上線</span>\n'
        f"      </li>"
    )


def render_page(cfg: dict[str, Any], items: list[dict[str, str]]) -> str:
    account = cfg["account"]
    brand = cfg["brand"]
    title = cfg["title"]
    lead = cfg["lead"]
    cta_text = cfg["cta_text"]
    total = len(items)
    published_count = sum(1 for it in items if it["post_id"])

    if cfg["grouped"]:
        by_loc: dict[str, list[dict[str, str]]] = {}
        for it in items:
            by_loc.setdefault(it["location"], []).append(it)
        sorted_locs = sorted(
            by_loc.keys(),
            key=lambda loc: (1 if loc == "其他" else 0, -len(by_loc[loc]), loc),
        )
        nav_pills = "\n".join(
            f'      <a class="pill" href="#loc-{idx}">{html.escape(loc)}<span>{len(by_loc[loc])}</span></a>'
            for idx, loc in enumerate(sorted_locs, 1)
        )
        nav_html = f'    <nav class="pills" aria-label="依地點跳轉">\n{nav_pills}\n    </nav>\n'

        sections: list[str] = []
        for idx, loc in enumerate(sorted_locs, 1):
            loc_items = by_loc[loc]
            li_html = "\n".join(render_item_html(it) for it in loc_items)
            sections.append(
                f'    <section class="group" id="loc-{idx}">\n'
                f'      <div class="group-head">\n'
                f'        <h2>{html.escape(loc)}</h2>\n'
                f'        <span class="group-count">{len(loc_items)} 則</span>\n'
                f"      </div>\n"
                f'      <ul class="list">\n{li_html}\n      </ul>\n'
                f"    </section>"
            )
        body_html = nav_html + "\n".join(sections)
    else:
        li_html = "\n".join(render_item_html(it) for it in items)
        body_html = (
            f'    <section class="group">\n'
            f'      <ul class="list">\n{li_html}\n      </ul>\n'
            f"    </section>"
        )

    return f"""<!doctype html>
<html lang="zh-Hant-TW">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{html.escape(title)}｜{html.escape(brand)}</title>
  <meta name="description" content="{html.escape(lead)}">
  <style>
    :root {{
      --bg: #f2f2f7;
      --surface: #ffffff;
      --label: #1d1d1f;
      --label-2: rgba(60, 60, 67, 0.68);
      --separator: rgba(60, 60, 67, 0.16);
      --fill: rgba(118, 118, 128, 0.12);
      --tint: #007aff;
      --tint-soft: rgba(0, 122, 255, 0.12);
      --shadow: 0 1px 2px rgba(0, 0, 0, 0.05), 0 6px 20px rgba(0, 0, 0, 0.04);
      --font-text: -apple-system, BlinkMacSystemFont, "SF Pro Text", "PingFang TC", "Noto Sans TC", "Microsoft JhengHei", system-ui, sans-serif;
      --font-display: -apple-system, BlinkMacSystemFont, "SF Pro Display", "PingFang TC", "Noto Sans TC", "Microsoft JhengHei", system-ui, sans-serif;
      --radius-l: 18px;
      --radius-m: 12px;
      --gutter: 18px;
      --content: 760px;
      color-scheme: light;
    }}
    @media (prefers-color-scheme: dark) {{
      :root {{
        --bg: #000000;
        --surface: #1c1c1e;
        --label: #f5f5f7;
        --label-2: rgba(235, 235, 245, 0.68);
        --separator: rgba(84, 84, 88, 0.6);
        --fill: rgba(118, 118, 128, 0.24);
        --tint: #0a84ff;
        --tint-soft: rgba(10, 132, 255, 0.2);
        --shadow: 0 1px 2px rgba(0, 0, 0, 0.4);
        color-scheme: dark;
      }}
    }}
    * {{ box-sizing: border-box; }}
    html {{ scroll-behavior: smooth; -webkit-text-size-adjust: 100%; }}
    body {{
      margin: 0;
      background: var(--bg);
      color: var(--label);
      font-family: var(--font-text);
      font-size: 16px;
      line-height: 1.55;
      -webkit-font-smoothing: antialiased;
      overflow-x: hidden;
    }}
    a {{ color: var(--tint); text-decoration: none; }}
    a:hover {{ text-decoration: underline; }}
    :focus-visible {{ outline: 3px solid var(--tint); outline-offset: 2px; border-radius: 6px; }}

    .wrap {{
      width: min(100% - 2 * var(--gutter), var(--content));
      margin: 0 auto;
      padding: 36px 0 56px;
    }}
    header {{ margin-bottom: 20px; }}
    .eyebrow {{
      margin: 0 0 6px;
      font-size: 13px;
      font-weight: 600;
      color: var(--label-2);
      letter-spacing: 0.02em;
    }}
    h1 {{
      margin: 0 0 10px;
      font: 700 clamp(28px, 6vw, 40px)/1.15 var(--font-display);
      letter-spacing: -0.025em;
    }}
    .lead {{
      margin: 0 0 12px;
      color: var(--label-2);
      font-size: 16px;
    }}
    .meta {{
      margin: 0;
      font-size: 13px;
      color: var(--label-2);
      font-variant-numeric: tabular-nums;
    }}

    .search-wrap {{
      margin: 16px 0 20px;
    }}
    .search-input {{
      width: 100%;
      padding: 11px 14px;
      border-radius: var(--radius-m);
      border: 0.5px solid var(--separator);
      background: var(--surface);
      color: var(--label);
      font: inherit;
      font-size: 15px;
    }}
    .search-input::placeholder {{ color: var(--label-2); }}

    .pills {{
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin: 0 0 22px;
    }}
    .pill {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 6px 12px;
      border-radius: 999px;
      background: var(--surface);
      border: 0.5px solid var(--separator);
      color: var(--label);
      font-size: 13px;
      font-weight: 500;
      max-width: 100%;
    }}
    .pill span {{
      color: var(--label-2);
      font-variant-numeric: tabular-nums;
    }}
    .pill:hover {{
      text-decoration: none;
      border-color: var(--tint);
      color: var(--tint);
    }}

    .group {{
      margin-bottom: 22px;
    }}
    .group-head {{
      display: flex;
      align-items: baseline;
      justify-content: space-between;
      gap: 12px;
      margin: 0 4px 10px;
    }}
    .group-head h2 {{
      margin: 0;
      font: 700 20px/1.25 var(--font-display);
      letter-spacing: -0.015em;
    }}
    .group-count {{
      font-size: 13px;
      color: var(--label-2);
      font-variant-numeric: tabular-nums;
    }}

    .list {{
      list-style: none;
      margin: 0;
      padding: 0;
      background: var(--surface);
      border: 0.5px solid var(--separator);
      border-radius: var(--radius-l);
      box-shadow: var(--shadow);
      overflow: hidden;
    }}
    .item {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      padding: 14px 16px;
      border-bottom: 0.5px solid var(--separator);
      min-width: 0;
    }}
    .item:last-child {{ border-bottom: 0; }}
    .item-title {{
      flex: 1 1 auto;
      min-width: 0;
      font-size: 15px;
      line-height: 1.45;
      overflow-wrap: anywhere;
    }}
    .item-link {{
      flex: none;
      padding: 6px 12px;
      border-radius: 999px;
      background: var(--tint-soft);
      color: var(--tint);
      font-size: 13px;
      font-weight: 600;
      white-space: nowrap;
    }}
    .item-link:hover {{ text-decoration: none; opacity: 0.85; }}
    .item-badge {{
      flex: none;
      padding: 5px 10px;
      border-radius: 999px;
      background: var(--fill);
      color: var(--label-2);
      font-size: 12px;
      font-weight: 500;
      white-space: nowrap;
    }}
    .empty-msg {{
      display: none;
      margin: 16px 0;
      text-align: center;
      color: var(--label-2);
      font-size: 14px;
    }}

    .cta-box {{
      margin-top: 28px;
      padding: 20px;
      background: var(--surface);
      border: 0.5px solid var(--separator);
      border-radius: var(--radius-l);
      box-shadow: var(--shadow);
      display: flex;
      flex-direction: column;
      gap: 12px;
    }}
    .cta-text {{
      margin: 0;
      font-size: 15px;
      color: var(--label-2);
    }}
    .follow-btn {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      align-self: flex-start;
      padding: 10px 18px;
      border-radius: 999px;
      background: var(--tint);
      color: #ffffff;
      font-size: 15px;
      font-weight: 600;
    }}
    .follow-btn:hover {{ text-decoration: none; opacity: 0.92; }}
    #subscribe {{ min-height: 0; }}
  </style>
</head>
<body>
  <main class="wrap">
    <header>
      <p class="eyebrow">{html.escape(brand)}｜@{html.escape(account)}</p>
      <h1>{html.escape(title)}</h1>
      <p class="lead">{html.escape(lead)}</p>
      <p class="meta">共 {total} 則（已上線 {published_count} 則）</p>
    </header>

    <div class="search-wrap">
      <input class="search-input" id="q" type="search" placeholder="輸入關鍵字篩選標題…" aria-label="篩選標題">
    </div>

{body_html}

    <p class="empty-msg" id="empty-msg">找不到符合的項目。</p>

    <footer class="cta-box">
      <p class="cta-text">{html.escape(cta_text)}</p>
      <a class="follow-btn" href="https://www.instagram.com/{html.escape(account)}/" target="_blank" rel="noopener noreferrer">追蹤 @{html.escape(account)}</a>
      <div id="subscribe"></div>
    </footer>
  </main>

  <script>
    (function () {{
      var input = document.getElementById("q");
      var empty = document.getElementById("empty-msg");
      if (!input) return;
      input.addEventListener("input", function () {{
        var kw = input.value.trim().toLowerCase();
        var visible = 0;
        document.querySelectorAll(".group").forEach(function (group) {{
          var shownInGroup = 0;
          group.querySelectorAll(".item").forEach(function (el) {{
            var text = (el.getAttribute("data-title") || "").toLowerCase();
            var match = !kw || text.indexOf(kw) !== -1;
            el.style.display = match ? "" : "none";
            if (match) {{
              shownInGroup++;
              visible++;
            }}
          }});
          group.style.display = shownInGroup > 0 ? "" : "none";
        }});
        if (empty) empty.style.display = visible === 0 ? "block" : "none";
      }});
    }})();
  </script>
</body>
</html>
"""


def main() -> None:
    with open(QUEUE_CSV, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    permalinks = load_permalinks()

    for cfg in CHANNELS:
        items = extract_items(
            rows=rows,
            account=cfg["account"],
            permalinks=permalinks,
            prefer_carousel_title=cfg["prefer_carousel_title"],
        )
        out_dir = REPO_ROOT / cfg["dir"]
        os.makedirs(out_dir, exist_ok=True)
        out_path = out_dir / "index.html"
        out_path.write_text(render_page(cfg, items), encoding="utf-8")
        pub = sum(1 for it in items if it["post_id"])
        print(f"已產生 {out_path.relative_to(REPO_ROOT)}（共 {len(items)} 則，已上線 {pub} 則）")


if __name__ == "__main__":
    main()
