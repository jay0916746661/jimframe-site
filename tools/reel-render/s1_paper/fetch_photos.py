#!/usr/bin/env python3
"""Wikimedia Commons 抓圖工具（S1 紙卡模板用）。

遵循 Wikimedia Commons API 禮儀：
- User-Agent 帶明確專案說明
- 每次 API / 圖片請求間隔至少 4 秒
- 遇 HTTP 429 依 Retry-After 等待後重試（最多 3 次）
- 只收公有領域（PD / CC0）或 CC BY / CC BY-SA（排除 NC）
- 儲存前自動壓縮至 1MB 以下 JPEG

用法：
  python3 fetch_photos.py --search "Frankie Manning" --limit 5
  python3 fetch_photos.py --file "File:Frankie_Manning.jpg" --out tools/reel-render/s1_paper/photos/frankie.jpg
"""
import argparse
import io
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image

API = "https://commons.wikimedia.org/w/api.php"
UA = "jimframe-s1-paper/1.0 (https://github.com/jay0916746661/jimframe-site; educational dance history reels)"
OK_LICENSE = re.compile(
    r"^(public domain|pd|cc0|cc by(-sa)? ?[0-9.]*|cc-by(-sa)?-[0-9.]+)", re.I
)
MIN_INTERVAL = 4.0
MAX_RETRIES = 3
MAX_BYTES = 950 * 1024  # < 1MB

_last_req = 0.0


def _throttle():
    global _last_req
    now = time.monotonic()
    wait = MIN_INTERVAL - (now - _last_req)
    if wait > 0:
        time.sleep(wait)
    _last_req = time.monotonic()


def http_get(url: str) -> bytes:
    for attempt in range(MAX_RETRIES + 1):
        _throttle()
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return resp.read()
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < MAX_RETRIES:
                ra = e.headers.get("Retry-After")
                try:
                    wait = max(MIN_INTERVAL, float(ra)) if ra else MIN_INTERVAL * (attempt + 2)
                except ValueError:
                    wait = MIN_INTERVAL * (attempt + 2)
                print(f"[429] Retry-After={ra}, waiting {wait:.1f}s (attempt {attempt + 1}/{MAX_RETRIES})", file=sys.stderr, flush=True)
                time.sleep(wait)
                continue
            raise
        except Exception as e:
            if attempt < MAX_RETRIES:
                wait = MIN_INTERVAL * (attempt + 1)
                print(f"[err] {e}, waiting {wait:.1f}s (attempt {attempt + 1}/{MAX_RETRIES})", file=sys.stderr, flush=True)
                time.sleep(wait)
                continue
            raise
    raise RuntimeError(f"Failed after {MAX_RETRIES} retries: {url}")


def strip_html(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html or "")).strip()


def query_commons(query: str, limit: int = 8, width: int = 1200) -> list[dict]:
    if query.startswith("File:"):
        params = {"titles": query}
    else:
        params = {
            "generator": "search",
            "gsrnamespace": 6,
            "gsrsearch": f"{query} filetype:bitmap",
            "gsrlimit": limit,
        }
    params.update(
        {
            "action": "query",
            "format": "json",
            "prop": "imageinfo",
            "iiprop": "url|extmetadata|size|mime",
            "iiurlwidth": width,
        }
    )
    raw = http_get(API + "?" + urllib.parse.urlencode(params))
    pages = json.loads(raw).get("query", {}).get("pages", {})
    pages = sorted(pages.values(), key=lambda x: x.get("index", 0))
    results = []
    for pg in pages:
        ii_list = pg.get("imageinfo") or []
        if not ii_list:
            continue
        ii = ii_list[0]
        md = ii.get("extmetadata", {})
        lic = strip_html(md.get("LicenseShortName", {}).get("value", ""))
        if not OK_LICENSE.match(lic) or "nc" in re.split(r"[\s-]+", lic.lower()):
            continue
        if ii.get("width", 0) < 400:
            continue
        results.append(
            {
                "title": pg.get("title", ""),
                "thumb": ii.get("thumburl") or ii.get("url"),
                "url": ii.get("url"),
                "page": ii.get("descriptionurl", ""),
                "w": ii.get("width", 0),
                "h": ii.get("height", 0),
                "license": lic,
                "artist": strip_html(md.get("Artist", {}).get("value", ""))[:120],
                "date": strip_html(md.get("DateTimeOriginal", {}).get("value", ""))[:40],
                "desc": strip_html(md.get("ImageDescription", {}).get("value", ""))[:200],
            }
        )
    return results


def save_under_1mb(data: bytes, out_path: Path, max_dim: int = 1400) -> int:
    im = Image.open(io.BytesIO(data)).convert("RGB")
    if max(im.size) > max_dim:
        im.thumbnail((max_dim, max_dim), Image.LANCZOS)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    for q in (90, 82, 74, 65, 55):
        buf = io.BytesIO()
        im.save(buf, format="JPEG", quality=q, optimize=True)
        if buf.tell() <= MAX_BYTES:
            out_path.write_bytes(buf.getvalue())
            return buf.tell()
    raise RuntimeError(f"Could not compress image under {MAX_BYTES} bytes")


def main():
    ap = argparse.ArgumentParser(description="Fetch licensed photos from Wikimedia Commons for S1 paper reels.")
    ap.add_argument("--search", help="Search query on Wikimedia Commons")
    ap.add_argument("--file", help="Exact Commons File: title to download")
    ap.add_argument("--limit", type=int, default=8)
    ap.add_argument("--out", help="Output JPEG path (when using --file)")
    args = ap.parse_args()

    if args.search:
        res = query_commons(args.search, limit=args.limit)
        print(json.dumps(res, ensure_ascii=False, indent=2))
    elif args.file:
        if not args.out:
            ap.error("--out is required with --file")
        res = query_commons(args.file, limit=1)
        if not res:
            print(f"No usable licensed file found for {args.file}", file=sys.stderr)
            sys.exit(1)
        info = res[0]
        raw = http_get(info["thumb"])
        size = save_under_1mb(raw, Path(args.out))
        info["saved_path"] = args.out
        info["saved_bytes"] = size
        print(json.dumps(info, ensure_ascii=False, indent=2))
    else:
        ap.error("Provide --search or --file")


if __name__ == "__main__":
    main()
