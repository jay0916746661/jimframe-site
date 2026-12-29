#!/usr/bin/env python3
"""Wikimedia Commons 找圖（在 GitHub runner 上跑，避開雲端工作區被 429 限流）。

  python3 fetch.py spec.json --out out --per 4

spec.json：{"e02_p1": "Benz Patent-Motorwagen", "e02_p2": "File:Xxx.jpg", ...}
每個 key 抓前 N 張授權可用（PD／CC0／CC BY／CC BY-SA）的候選，存 out/<key>/<n>.jpg，
並寫 out/meta.json（標題、作者、授權、頁面網址、原始尺寸）。只讀 Commons，不改 repo。
"""
import argparse, json, re, sys, time, urllib.parse, urllib.request
from pathlib import Path

API = "https://commons.wikimedia.org/w/api.php"
UA = "jimframe-reel-render/1.0 (https://github.com/jay0916746661/jimframe-site)"
OK = re.compile(r"^(public domain|pd|cc0|cc by(-sa)? ?[0-9.]*|cc-by(-sa)?-[0-9.]+)", re.I)


def get(url, tries=5):
    for a in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            return urllib.request.urlopen(req, timeout=60).read()
        except Exception as e:
            wait = 4 * (a + 1)
            print("  重試", a, e, f"等 {wait}s", flush=True); time.sleep(wait)
    return None


def strip(html):
    return re.sub(r"<[^>]+>", "", html or "").strip()


def search(q, limit):
    size = {"iiurlwidth": 1600}
    if "|h=" in q:  # 長卷：用高度縮圖，例 "File:Xxx.jpg|h=1600"
        q, h = q.split("|h=", 1); size = {"iiurlheight": int(h)}
    if q.startswith("File:"):
        p = {"titles": q}
    else:
        p = {"generator": "search", "gsrnamespace": 6, "gsrsearch": q + " filetype:bitmap", "gsrlimit": limit}
    p.update({"action": "query", "format": "json", "prop": "imageinfo",
              "iiprop": "url|extmetadata|size|mime", **size})
    j = {}
    for a in range(6):  # 被限流時 API 會回 200＋error，以前會被當成「沒結果」
        raw = get(API + "?" + urllib.parse.urlencode(p))
        j = json.loads(raw) if raw else {"error": "no response"}
        if "error" not in j:
            break
        print("  API error，等一下再試", str(j["error"])[:120], flush=True); time.sleep(12 * (a + 1))
    if "query" not in j:
        print("  空結果", str(j)[:160], flush=True)
        return []
    pages = j["query"].get("pages", {})
    pages = sorted(pages.values(), key=lambda x: x.get("index", 0))
    out = []
    for pg in pages:
        ii = (pg.get("imageinfo") or [{}])[0]
        md = ii.get("extmetadata", {})
        lic = strip(md.get("LicenseShortName", {}).get("value", ""))
        if not OK.match(lic) or "nc" in lic.lower().split("-"):
            continue
        if ii.get("width", 0) < 500:
            continue
        out.append({"title": pg["title"], "thumb": ii.get("thumburl") or ii.get("url"),
                    "page": ii.get("descriptionurl"), "w": ii.get("width"), "h": ii.get("height"),
                    "license": lic, "artist": strip(md.get("Artist", {}).get("value", ""))[:120],
                    "date": strip(md.get("DateTimeOriginal", {}).get("value", ""))[:40],
                    "desc": strip(md.get("ImageDescription", {}).get("value", ""))[:200]})
    return out


def videos(q, limit):
    """真實影片：只存縮圖和片長、授權、來源，下載原片走 media-fetch。"""
    p = {"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6,
         "gsrsearch": q + " filetype:video", "gsrlimit": limit, "prop": "imageinfo",
         "iiprop": "url|extmetadata|size|mime", "iiurlwidth": 960}
    j = {}
    for a in range(6):
        raw = get(API + "?" + urllib.parse.urlencode(p))
        j = json.loads(raw) if raw else {"error": "no response"}
        if "error" not in j:
            break
        time.sleep(12 * (a + 1))
    out = []
    for pg in sorted(j.get("query", {}).get("pages", {}).values(), key=lambda x: x.get("index", 0)):
        ii = (pg.get("imageinfo") or [{}])[0]; md = ii.get("extmetadata", {})
        lic = strip(md.get("LicenseShortName", {}).get("value", ""))
        if not OK.match(lic) or "nc" in lic.lower().split("-"):
            continue
        out.append({"kind": "video", "title": pg["title"], "thumb": ii.get("thumburl"), "url": ii.get("url"),
                    "page": ii.get("descriptionurl"), "w": ii.get("width"), "h": ii.get("height"),
                    "sec": round(ii.get("duration") or 0), "bytes": ii.get("size"), "license": lic,
                    "artist": strip(md.get("Artist", {}).get("value", ""))[:120],
                    "date": strip(md.get("DateTimeOriginal", {}).get("value", ""))[:40],
                    "desc": strip(md.get("ImageDescription", {}).get("value", ""))[:200]})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec"); ap.add_argument("--out", default="out"); ap.add_argument("--per", type=int, default=4)
    a = ap.parse_args()
    spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    meta = {}
    for key, q in spec.items():
        qs = q if isinstance(q, list) else [q]
        got = []
        for one in qs:
            for c in (videos(one[6:], 12) if one.startswith('video:') else search(one, 12)):
                if c["title"] not in [g["title"] for g in got]:
                    got.append(c)
            time.sleep(3)
        got = got[: a.per * len(qs)]
        print(key, "→", len(got), flush=True)
        d = out / key; d.mkdir(exist_ok=True)
        keep = []
        for i, c in enumerate(got):
            b = get(c["thumb"]) if c.get("thumb") else None
            time.sleep(1.2)
            if not b:
                continue
            (d / f"{i}.jpg").write_bytes(b); c["file"] = f"{key}/{i}.jpg"; keep.append(c)
        meta[key] = keep
        (out / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
