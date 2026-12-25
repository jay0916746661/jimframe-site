"""全頻道留言關鍵字自動回覆（12/2 由藝術101 單帳號改成讀設定表）。
設定表 tools/meta-poster/autoreply_channels.csv：一列一個帳號（enabled、account、keyword、link、私訊文字、公開回覆），
改關鍵字或開新頻道只要改表格、不用改程式。文字裡的 {link} {link_short} 會自動換成網址。
- 找出 7 天內含關鍵字、還沒回過的留言 → 有私訊權限就私訊（Private Reply）並公開回「已私訊」；沒有就公開回網址。
- DRY_RUN=1 只列出不送出。手動執行可用 IG_ACCOUNT／IG_KEYWORD 只跑某一個帳號或換關鍵字。
- 權杖 META_USER_TOKEN：公開回覆要 instagram_manage_comments，私訊要 instagram_manage_messages。
"""
import csv, json, os, sys, requests
from datetime import datetime, timezone, timedelta
sys.path.insert(0, os.path.dirname(__file__))
from meta import get, pages, API, IG_API, HOST, ig_login_accounts

HERE = os.path.dirname(__file__)
DRY = os.environ.get("DRY_RUN", "1") != "0"
MAX = int(os.environ.get("MAX_REPLIES", "30"))
ONLY = os.environ.get("IG_ACCOUNT", "").strip()
KW_OVERRIDE = os.environ.get("IG_KEYWORD", "").strip()
OLD_LOG = "social/insights/ig_autoreply_log.csv"
LOG = "social/insights/ig_autoreply_log_all.csv"
FIELDS = ["time", "mode", "account", "keyword", "post", "permalink", "username", "comment", "comment_id", "dm", "public", "note"]

with open(os.path.join(HERE, "autoreply_channels.csv"), encoding="utf-8-sig", newline="") as f:
    CONF = [r for r in csv.DictReader(f) if r.get("enabled", "").strip() == "1"]
if ONLY:
    CONF = [r for r in CONF if r["account"] == ONLY]
if KW_OVERRIDE and ONLY:
    for r in CONF:
        r["keyword"] = KW_OVERRIDE


def fill(t, link):
    return (t or "").replace("{link}", link).replace("{link_short}", link.replace("https://", "").rstrip("/"))


def caption_digest(cap, limit=850):
    """把貼文自己的文案整理成私訊用的重點：開頭一句、出處、每段小標＋第一句、今天試試看。只重排原文，不另外生內容。"""
    lines = [l.strip() for l in (cap or "").splitlines()]
    out, src, act = [], "", ""
    first = next((l for l in lines if l), "")
    if first:
        out.append(first)
    for i, l in enumerate(lines):
        if l.startswith("▍"):
            nxt = next((x for x in lines[i + 1:] if x), "")
            sent = nxt.split("。")[0] + "。" if "。" in nxt else nxt
            out.append(f"・{l.lstrip('▍').strip()}：{sent}")
        elif "出處" in l:
            src = l.lstrip("📖").strip()
        elif l.startswith("📝"):
            act = l
    if len(out) <= 1:  # 輪播／書單型沒有小標：取前幾段
        out += [l for l in lines[1:] if l and not l.startswith("#") and "留言" not in l][:6]
    if act:
        out.append(act)
    if src:
        out.append(src)
    text = "\n".join(out)
    return text if len(text) <= limit else text[:limit].rsplit("\n", 1)[0]


done = set()
for path in (OLD_LOG, LOG):
    if os.path.exists(path):
        with open(path, encoding="utf-8-sig") as f:
            done |= {r["comment_id"] for r in csv.DictReader(f) if r.get("mode") == "live"}

perms = {p["permission"] for p in get("me/permissions").get("data", []) if p.get("status") == "granted"}
print("已授權：", ", ".join(sorted(perms)))
print("私訊權限：", "有" if "instagram_manage_messages" in perms else "沒有（只會公開回網址）")
PAGES = {(p.get("instagram_business_account") or {}).get("username"): p for p in pages()}
# 沒綁粉專的帳號（jimframe…）：用「Instagram 登入」權杖，走 graph.instagram.com
LOGIN = ig_login_accounts() if os.environ.get("IG_LOGIN_TOKENS", "").strip(", \n") else {}


def login_can_dm(tok):
    """讀得到對話清單＝權杖有私訊權限。只看成功或失敗，不印任何對話內容。"""
    try:
        get("me/conversations", tok, platform="instagram", limit=1)
        return True, ""
    except RuntimeError as e:
        return False, str(e)[:160]


since = datetime.now(timezone.utc) - timedelta(days=7)


def post(url, data, tok):
    r = requests.post(url, data=data, timeout=60)
    body = r.json()
    if "error" in body:
        raise RuntimeError(body["error"].get("message", "").replace(tok, "***"))
    return body


rows, budget = [], MAX
for cf in CONF:
    acct, kw, link = cf["account"], cf["keyword"], cf["link"].strip()
    page = PAGES.get(acct)
    if page:
        igid, tok, base = page["instagram_business_account"]["id"], page["access_token"], API
        dm_url, can_dm = f"{API}/{page['id']}/messages", "instagram_manage_messages" in perms
    elif acct in LOGIN:
        igid, tok = LOGIN[acct]
        base = HOST.get(tok, IG_API)
        dm_url = f"{base}/{igid}/messages"
        can_dm, why = login_can_dm(tok)
        print(f"[{acct}] Instagram 登入權杖，私訊權限：{'有' if can_dm else '沒有｜' + why}")
    else:
        print(f"[{acct}] 找不到（粉專沒綁這個 IG 或權杖沒勾它），跳過")
        continue
    dm_text, ok_txt, fb_txt = fill(cf["dm_text"], link), fill(cf["public_ok"], link), fill(cf["public_fallback"], link)
    if not link and "{caption_digest}" not in cf["dm_text"]:
        print(f"[{acct}] 沒有網址也沒有 {{caption_digest}}，跳過")
        continue
    media = get(f"{igid}/media", tok, fields="id,caption,timestamp,permalink,comments_count", limit=30)["data"]
    todo = []
    for m in media:
        if not m.get("comments_count"):
            continue
        cs = get(f"{m['id']}/comments", tok, fields="id,text,username,timestamp,replies{username,text}", limit=100)["data"]
        for c in cs:
            t = datetime.strptime(c["timestamp"], "%Y-%m-%dT%H:%M:%S%z")
            if kw not in (c.get("text") or "") or c.get("username") == acct or t < since or c["id"] in done:
                continue
            if any(r.get("username") == acct for r in (c.get("replies") or {}).get("data", [])):
                continue
            todo.append((m, c))
    print(f"[{acct}] 待處理 {len(todo)} 則（7 天內、含「{kw}」、還沒回過）；{'試跑不送出' if DRY else '正式送出'}")
    for m, c in todo[:budget]:
        budget -= 1
        dm_now = dm_text.replace("{caption_digest}", caption_digest(m.get("caption")))
        row = {"time": datetime.now(timezone.utc).isoformat(timespec="seconds"), "mode": "dry" if DRY else "live",
               "account": acct, "keyword": kw,
               "post": (m.get("caption") or "").split("\n")[0][:30], "permalink": m["permalink"],
               "username": c.get("username", ""), "comment": c.get("text", ""), "comment_id": c["id"],
               "dm": "", "public": "", "note": ""}
        if DRY:
            row["dm"], row["public"] = "（會試私訊：" + dm_now[:60].replace("\n", " ") + "…）", f"（成功回：{ok_txt}；失敗回：{fb_txt}）"
        else:
            if not can_dm:
                row["dm"], public = "略過（權杖沒有私訊權限）", fb_txt
            else:
                try:
                    post(dm_url, {"recipient": json.dumps({"comment_id": c["id"]}),
                                                       "message": json.dumps({"text": dm_now}, ensure_ascii=False),
                                                       "access_token": tok}, tok)
                    row["dm"], public = "成功", ok_txt
                except RuntimeError as e:
                    row["dm"], row["note"], public = "失敗", str(e)[:200], fb_txt
            try:
                post(f"{base}/{c['id']}/replies", {"message": public, "access_token": tok}, tok)
                row["public"] = public
            except RuntimeError as e:
                row["public"] = "失敗"
                row["note"] = (row["note"] + " | 公開：" + str(e)[:200]).strip(" |")
        print(f"- [{acct}] @{row['username']}「{row['comment']}」私訊：{row['dm']}｜公開：{row['public']} {row['note']}")
        rows.append(row)
    if budget <= 0:
        print("這次額度用完，剩下的下次再回")
        break

os.makedirs(os.path.dirname(LOG), exist_ok=True)
new = not os.path.exists(LOG)
with open(LOG, "a", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, FIELDS)
    if new:
        w.writeheader()
    w.writerows(rows)
if not DRY and any(r["public"] == "失敗" for r in rows):
    sys.exit(1)
