"""藝術101 留言關鍵字自動回覆：找出含「名畫」的新留言 → 先試私訊回覆（Private Reply）→ 再公開回一句。
- 只處理 7 天內的留言（IG 私訊回覆只能在 7 天內）、每次最多 MAX 則、同一則留言只處理一次（記在 LOG）。
- DRY_RUN=1（預設）只列出會回覆誰、回什麼，不送出。
- 權杖沿用 META_USER_TOKEN，公開回覆要 instagram_manage_comments，私訊回覆要 instagram_manage_messages。
"""
import csv, os, sys, requests
from datetime import datetime, timezone, timedelta
sys.path.insert(0, os.path.dirname(__file__))
from meta import get, pages, API

ACCOUNT = os.environ.get("IG_ACCOUNT", "art101.tw")
KEYWORD = os.environ.get("IG_KEYWORD", "名畫")
DRY = os.environ.get("DRY_RUN", "1") != "0"
MAX = int(os.environ.get("MAX_REPLIES", "30"))
LINK = os.environ.get("REPLY_LINK", "https://art101tw.github.io")
LOG = "social/insights/ig_autoreply_log.csv"
FIELDS = ["time", "mode", "post", "permalink", "username", "comment", "comment_id", "dm", "public", "note"]

DM_TEXT = (f"嗨！謝謝你留言「{KEYWORD}」🎨\n"
           f"每一幅名畫背後的完整故事都整理在這裡 👉 {LINK}\n"
           "也可以在網站訂閱電子報，每週一篇名畫故事寄到你的信箱 📩")
PUBLIC_OK = "已經私訊給你囉 📩 沒看到的話，點一下「訊息請求」"
PUBLIC_FALLBACK = f"完整故事整理在 {LINK.replace('https://', '')}（個人檔案也有連結）🎨"

done = set()
if os.path.exists(LOG):
    with open(LOG, encoding="utf-8-sig") as f:
        done = {r["comment_id"] for r in csv.DictReader(f) if r.get("mode") == "live"}

perms = {p["permission"] for p in get("me/permissions").get("data", []) if p.get("status") == "granted"}
print("已授權：", ", ".join(sorted(perms)))
page = next(p for p in pages() if (p.get("instagram_business_account") or {}).get("username") == ACCOUNT)
igid, tok, page_id = page["instagram_business_account"]["id"], page["access_token"], page["id"]
since = datetime.now(timezone.utc) - timedelta(days=7)
media = get(f"{igid}/media", tok, fields="id,caption,timestamp,permalink,comments_count", limit=60)["data"]

todo = []
for m in media:
    if not m.get("comments_count"):
        continue
    cs = get(f"{m['id']}/comments", tok, fields="id,text,username,timestamp,replies{username,text}", limit=100)["data"]
    for c in cs:
        t = datetime.strptime(c["timestamp"], "%Y-%m-%dT%H:%M:%S%z")
        if KEYWORD not in (c.get("text") or "") or c.get("username") == ACCOUNT or t < since or c["id"] in done:
            continue
        if any(r.get("username") == ACCOUNT for r in (c.get("replies") or {}).get("data", [])):
            continue
        todo.append((m, c))
print(f"待處理 {len(todo)} 則（7 天內、含「{KEYWORD}」、還沒回過）；這次最多 {MAX} 則；{'試跑不送出' if DRY else '正式送出'}")


def post(url, data):
    r = requests.post(url, data=data, timeout=60)
    body = r.json()
    if "error" in body:
        raise RuntimeError(body["error"].get("message", "").replace(tok, "***"))
    return body


rows = []
for m, c in todo[:MAX]:
    row = {"time": datetime.now(timezone.utc).isoformat(timespec="seconds"), "mode": "dry" if DRY else "live",
           "post": (m.get("caption") or "").split("\n")[0][:30], "permalink": m["permalink"],
           "username": c.get("username", ""), "comment": c.get("text", ""), "comment_id": c["id"],
           "dm": "", "public": "", "note": ""}
    if DRY:
        row["dm"], row["public"] = "（會試私訊）", "（成功回：" + PUBLIC_OK + "；失敗回：" + PUBLIC_FALLBACK + "）"
    else:
        if "instagram_manage_messages" not in perms:
            row["dm"], public = "略過（權杖沒有私訊權限）", PUBLIC_FALLBACK
        else:
          try:
            post(f"{API}/{page_id}/messages", {"recipient": '{"comment_id":"%s"}' % c["id"],
                                               "message": '{"text":%s}' % __import__("json").dumps(DM_TEXT),
                                               "access_token": tok})
            row["dm"], public = "成功", PUBLIC_OK
          except RuntimeError as e:
            row["dm"], row["note"], public = "失敗", str(e)[:200], PUBLIC_FALLBACK
        try:
            post(f"{API}/{c['id']}/replies", {"message": public, "access_token": tok})
            row["public"] = public
        except RuntimeError as e:
            row["public"] = "失敗"
            row["note"] = (row["note"] + " | 公開：" + str(e)[:200]).strip(" |")
    print(f"- @{row['username']}「{row['comment']}」（{row['post']}）私訊：{row['dm']}｜公開：{row['public']} {row['note']}")
    rows.append(row)

os.makedirs(os.path.dirname(LOG), exist_ok=True)
new = not os.path.exists(LOG)
with open(LOG, "a", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, FIELDS)
    if new:
        w.writeheader()
    w.writerows(rows)
if not DRY and any(r["public"] == "失敗" for r in rows):
    sys.exit(1)
