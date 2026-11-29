"""YouTube 數據（只讀）：17 個頻道的訂閱數、總觀看，以及每支影片的觀看／按讚／留言。

金鑰：YT_CLIENT_JSON＋YT_TOKEN_<代號>（跟 poster.py 同一組）。
讀不到的頻道只記下原因，不會讓整個流程失敗。
輸出：social/insights/yt_YYYYMMDD.csv、social/insights/yt_summary.md
"""
import csv
import io
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from poster import CHANNELS, TPE, service  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "social" / "insights"
COLUMNS = ["date", "channel", "name", "subscribers", "channel_views", "video_count",
           "video_id", "published_at", "title", "duration", "views", "likes", "comments", "note"]


def num(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return None


def channel_rows(key, name, yt, date):
    ch = yt.channels().list(part="statistics,contentDetails", mine=True).execute()["items"][0]
    st = ch.get("statistics", {})
    base = {"date": date, "channel": key, "name": name,
            "subscribers": "" if st.get("hiddenSubscriberCount") else st.get("subscriberCount"),
            "channel_views": st.get("viewCount"), "video_count": st.get("videoCount")}
    uploads = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, token = [], None
    while True:
        res = yt.playlistItems().list(part="contentDetails", playlistId=uploads,
                                      maxResults=50, pageToken=token).execute()
        ids += [i["contentDetails"]["videoId"] for i in res.get("items", [])]
        token = res.get("nextPageToken")
        if not token or len(ids) >= 500:
            break
    rows = []
    for i in range(0, len(ids), 50):
        res = yt.videos().list(part="snippet,statistics,contentDetails",
                               id=",".join(ids[i:i + 50])).execute()
        for v in res.get("items", []):
            s = v.get("statistics", {})
            rows.append({**base, "video_id": v["id"],
                         "published_at": v["snippet"].get("publishedAt", ""),
                         "title": v["snippet"].get("title", "")[:80],
                         "duration": v.get("contentDetails", {}).get("duration", ""),
                         "views": s.get("viewCount"), "likes": s.get("likeCount"),
                         "comments": s.get("commentCount"), "note": ""})
    if not rows:
        rows.append({**base, "note": "沒有影片"})
    return rows


def render(now, rows, problems, csv_name):
    by = {}
    for r in rows:
        by.setdefault(r["channel"], []).append(r)
    lines = [f"### YouTube 數據（{now:%Y-%m-%d}）", "", f"資料檔：`{csv_name}`。", "",
             "| 頻道 | 訂閱 | 總觀看 | 影片數 | 觀看最高的一支 |", "|---|---|---|---|---|"]
    order = sorted(by.values(), key=lambda rs: -(num(rs[0]["subscribers"]) or 0))
    for rs in order:
        r0 = rs[0]
        vids = [r for r in rs if r.get("video_id")]
        best = max(vids, key=lambda r: num(r["views"]) or 0) if vids else None
        best_txt = f"{best['title'][:24]}（{best['views']}）" if best else "—"
        sub = r0["subscribers"] if r0["subscribers"] not in ("", None) else "隱藏"
        lines.append(f"| {r0['name']} | {sub} | {r0['channel_views'] or 0} | {r0['video_count'] or 0} | {best_txt} |")
    if problems:
        lines += ["", "**讀不到的頻道（不影響其他頻道）**", ""]
        lines += [f"- {n}：{why}" for n, why in problems]
    return "\n".join(lines) + "\n"


def main():
    now = datetime.now(TPE)
    date = f"{now:%Y-%m-%d}"
    OUT.mkdir(parents=True, exist_ok=True)
    rows, problems = [], []
    for c in csv.DictReader(CHANNELS.open(encoding="utf-8")):
        key, name = c["代號"], c["名稱"]
        try:
            yt = service(key)
        except Exception as e:  # noqa: BLE001
            problems.append((name, f"金鑰設定有誤：{str(e)[:100]}"))
            continue
        if not yt:
            problems.append((name, f"缺 YT_TOKEN_{key.upper()}"))
            continue
        try:
            got = channel_rows(key, name, yt, date)
            rows += got
            print(f"{name}：{len([r for r in got if r.get('video_id')])} 支影片", flush=True)
        except Exception as e:  # noqa: BLE001
            msg = str(e)
            hint = "金鑰過期或被撤銷，要重跑 auth.py" if "invalid_grant" in msg else msg[:120]
            problems.append((name, hint))
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=COLUMNS, lineterminator="\n", extrasaction="ignore")
    w.writeheader()
    w.writerows(rows)
    csv_name = f"yt_{now:%Y%m%d}.csv"
    (OUT / csv_name).write_bytes(buf.getvalue().encode("utf-8-sig"))
    md = render(now, rows, problems, csv_name)
    (OUT / "yt_summary.md").write_text(md, encoding="utf-8")
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
