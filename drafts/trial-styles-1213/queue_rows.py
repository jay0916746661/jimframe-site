#!/usr/bin/env python3
"""40 支風格試驗片 → ig_queue.csv 的列（trial=SS_PERFORMANCE，status 待發）。
每頻道每天一支，12/15–12/24，22:10／22:15／22:20／22:25 錯開；風格輪流排，方便比較。"""
import csv, json, sys
from datetime import date, timedelta
from pathlib import Path
HERE = Path(__file__).resolve().parent
S = json.loads((HERE / "scripts.json").read_text(encoding="utf-8"))
IMG = json.loads((HERE / "images.json").read_text(encoding="utf-8"))

ACC = {"jazz": ("jazz101tw", "jazz101", "22:10"), "art": ("art101.tw", "art101", "22:15"),
       "coffee": ("coffeestory101", "coffeestory101", "22:20"), "photo": ("jimframe", "jimframe", "22:25")}
TAGS = {"jazz": "#爵士101 #爵士樂 #聽爵士 #jazz", "art": "#藝術101 #藝術 #看展 #art",
        "coffee": "#咖啡101 #咖啡 #咖啡知識 #coffee", "photo": "#拍照這件事 #攝影 #拍照技巧 #手機攝影"}
EMO = {"jazz": "🎷", "art": "🎨", "coffee": "☕", "photo": "📷"}
STYLE = {"S7": "S7 復古海報印刷", "S5": "S5 資訊圖解", "S3": "S3 檔案紀錄片", "S2": "S2 拼貼雜誌風"}
SRC = {"a01": "", "c10": "資料：Best of Panama 2025 拍賣結果（GCR、Sprudge 報導）。",
       "a07": "", "c01": ""}
ROT = ["S7", "S5", "S3", "S2", "S7", "S3", "S7", "S2", "S5", "S7"]


def caption(eid, s):
    ch = s["ch"]; L = s["lines"]
    if s["type"] == "E英文":
        body = L[0] + " " + EMO[ch] + "\n\n" + "\n".join(L[1:])
    else:
        body = L[0] + EMO[ch] + "\n\n" + "\n".join(L[1:])
    extra = []
    if SRC.get(eid): extra.append(SRC[eid])
    if eid in IMG:
        cr = sorted({v["credit"] for v in IMG[eid]["images"].values()})
        extra.append("圖片：" + "；".join(cr))
    return body + ("\n\n" + "\n".join(extra) if extra else "") + "\n\n" + TAGS[ch]


def rows():
    out = []
    for ch in ACC:
        acc, d, hm = ACC[ch]
        eps = [(k, v) for k, v in S.items() if v["ch"] == ch]
        pool = {st: [e for e in eps if e[1]["style"] == st] for st in ("S7", "S5", "S3", "S2")}
        order = []
        for st in ROT:
            if pool[st]: order.append(pool[st].pop(0))
        for k, v in eps:
            if all(k != o[0] for o in order): order.append((k, v))
        for i, (eid, s) in enumerate(order):
            day = date(2026, 12, 15) + timedelta(days=i)
            rid = f"trial_{eid}_{s['style'].lower()}"
            out.append({"id": f"st-{eid}-{s['style'].lower()}-t", "account": acc, "publish_at": f"{day} {hm}",
                        "type": "reel", "media": f"social/media/{d}/trial/styles/{rid}.mp4",
                        "caption": caption(eid, s), "status": "待發", "post_id": "",
                        "note": f"風格試驗批 12/13：{STYLE[s['style']]}×{s['type']}（新題目，不配對正片；比同日正片與其他試驗片，72h 後看觀看／分享）｜render_styles.py",
                        "retry": "", "trial": "SS_PERFORMANCE", "collab": ""})
    return out


if __name__ == "__main__":
    q = Path(sys.argv[1])
    rs = list(csv.DictReader(q.open(encoding="utf-8")))
    fields = list(rs[0].keys())
    have = {r["id"] for r in rs}
    new = [r for r in rows() if r["id"] not in have]
    skip = set(sys.argv[2:])
    new = [r for r in new if not any(x in r["media"] for x in skip)]
    with q.open("a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, quoting=csv.QUOTE_ALL)
        for r in new: w.writerow({k: r.get(k, "") for k in fields})
    print("加了", len(new), "列")
