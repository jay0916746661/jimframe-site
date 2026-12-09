"""IG 定時發文：讀 ig_queue.csv，把「待發」且時間到了的輪播／Reel 用官方 API 發出去，結果寫回 csv。
token 只從環境變數 META_USER_TOKEN 讀（透過 meta.py），不寫進檔案、不印出來。

python ig_publish.py           發時間到了的
python ig_publish.py --check   只檢查權限與帳號，寫 ig_status.txt

規則
- publish_at 是台北時間。超過預定時間 3 小時還沒發的，標「逾時」不發，等 Jim 決定。
- 暫時性錯誤（2207085、內部錯誤、請稍後再試、rate limit）保持「待發」並累加 retry，
  下一輪自動再試；retry 滿 3 次才標「失敗」。其他錯誤直接標「失敗」。
- trial 欄填 MANUAL 或 SS_PERFORMANCE 就發成試用 Reel（只給非粉絲看，不推主頁）；
  留空＝照舊的正式 Reel。只對 type=reel 有效。
- 每次最多發 4 則。
- 正式 Reel（trial 留空）發成功後，會把同一支影片再發一則限動（2026-11-30 起）。
  影片不合限動規格（例如超過 60 秒）就改用封面圖（要是 jpg）；都不行就跳過。
  限動成功或失敗都不影響主貼文，結果記在 ig_story_log.csv。
  不想跟限動的帳號寫進 STORY_SKIP；整個關掉把 STORY_ON 改成 False。輪播與試用 Reel 不跟。
- media 是 repo 內的相對路徑，用 GitHub Pages 網址給 IG 抓（push 後約 1–2 分鐘才生效）。
"""
import json
import csv, sys, time, pathlib
from datetime import datetime, timedelta, timezone

import meta

TPE = timezone(timedelta(hours=8))
BASE = "https://jay0916746661.github.io/jimframe-site/"
HERE = pathlib.Path(__file__).parent
QUEUE = HERE / "ig_queue.csv"
STATUS = HERE / "ig_status.txt"
LATE = timedelta(hours=3)
FIELDS = ["id", "account", "publish_at", "type", "media", "caption", "status", "post_id", "note", "retry", "trial", "collab"]
STORY_LOG = HERE / "ig_story_log.csv"
STORY_ON = True          # 正式 Reel 發出後自動跟一則限動
STORY_SKIP = set()       # 不跟限動的帳號（填 ig_queue.csv 的 account）
MAX_RETRY = 3      # 暫時性錯誤重試到第幾次才真的標失敗
# Meta 這幾種錯誤是暫時性的，訊息自己就寫「請稍後再試」，標成失敗等於白白丟掉一則
TRANSIENT = ("2207085", "內部錯誤", "請稍後再試", "rate limit", "please try again", "temporarily")


def is_transient(msg):
    m = str(msg).lower()
    return any(k.lower() in m for k in TRANSIENT)


def accounts():
    out = {}
    for p in meta.pages():
        ig = p.get("instagram_business_account") or {}
        if ig.get("username"):
            out[ig["username"]] = (ig["id"], p["access_token"])
    out.update(meta.ig_login_accounts())  # 沒綁粉專、改用 Instagram 登入的帳號（例：perfume101tw）
    # 改過帳號名稱的：新舊名稱都認得（2026-11-28 tech101_ai 改名 philosophy101.tw）
    for new, old in RENAMED.items():
        if new in out and old not in out: out[old] = out[new]
        if old in out and new not in out: out[new] = out[old]
    return out

RENAMED = {"philosophy101.tw": "tech101_ai", "taipei.weekendmap": "astro_labtw"}  # 11/28 astro_labtw 改名 taipei.weekendmap（雙北週末地圖）


def wait_ready(cid, tok, tries=40):
    for _ in range(tries):
        st = meta.get(cid, tok, fields="status_code,status").get("status_code")
        if st == "FINISHED":
            return
        if st in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"素材處理失敗：{st}")
        time.sleep(15)
    raise RuntimeError("素材處理超過 10 分鐘")


def publish(row, igid, tok):
    urls = [meta.live_url(BASE + m) for m in row["media"].split()]
    cap = row["caption"]
    if row["type"] == "reel":
        extra = {}
        if len(urls) > 1 and urls[1].lower().endswith((".jpg", ".jpeg", ".png")):
            extra["cover_url"] = urls[1]  # media 第二個是圖片＝Reel 封面
        trial = (row.get("trial") or "").strip().upper()
        if trial:
            # 試用 Reel 只發給非粉絲，所以不能同時推到主頁（share_to_feed）
            # graduation_strategy：MANUAL＝自己在 App 裡決定要不要轉正式；SS_PERFORMANCE＝表現好就自動轉
            extra["trial_params"] = {"graduation_strategy": trial if trial == "SS_PERFORMANCE" else "MANUAL"}
        else:
            extra["share_to_feed"] = "true"
        collab = [u.strip().lstrip("@") for u in (row.get("collab") or "").replace(",", " ").split() if u.strip()]
        if collab:
            # 協作貼文：對方帳號要在 IG App 按「接受」才會出現在對方格子裡（最多 3 個）
            extra["collaborators"] = json.dumps(collab[:3])
        c = meta.post(f"{igid}/media", tok, media_type="REELS", video_url=urls[0], caption=cap, **extra)
        wait_ready(c["id"], tok)
        cid = c["id"]
    elif row["type"] == "carousel":
        kids = []
        for u in urls:
            k = meta.post(f"{igid}/media", tok, image_url=u, is_carousel_item="true")
            kids.append(k["id"])
        for k in kids:
            wait_ready(k, tok)
        c = meta.post(f"{igid}/media", tok, media_type="CAROUSEL", children=",".join(kids), caption=cap)
        wait_ready(c["id"], tok)
        cid = c["id"]
    elif row["type"] == "story":
        # 獨立限動：一張 JPEG 或一支影片，沒有文案、不能帶互動貼紙（API 限制）
        u = urls[0]
        arg = {"video_url": u} if u.lower().endswith((".mp4", ".mov")) else {"image_url": u}
        c = meta.post(f"{igid}/media", tok, media_type="STORIES", **arg)
        wait_ready(c["id"], tok)
        cid = c["id"]
    else:
        raise RuntimeError(f"不認得的 type：{row['type']}")
    # 「Media ID is not available」常是 IG 還沒準備好；同一個容器只能發一次，重試不會重複發
    for attempt in range(4):
        try:
            return meta.post(f"{igid}/media_publish", tok, creation_id=cid)["id"]
        except Exception:  # noqa: BLE001
            if attempt == 3:
                raise
            time.sleep(30)


def wants_story(row):
    if not STORY_ON or row["type"] != "reel" or (row.get("trial") or "").strip():
        return False
    return row["account"] not in STORY_SKIP


def story(row, igid, tok):
    """把剛發出的正式 Reel 再發成限動。回傳 (限動 id, 用了什麼)；全部失敗就丟出最後一個錯誤。"""
    urls = [meta.live_url(BASE + m) for m in row["media"].split()]
    tries = [("影片", {"video_url": urls[0]})]
    if len(urls) > 1 and urls[1].lower().endswith((".jpg", ".jpeg")):
        tries.append(("封面圖", {"image_url": urls[1]}))
    last = None
    for kind, arg in tries:
        try:
            c = meta.post(f"{igid}/media", tok, media_type="STORIES", **arg)
            wait_ready(c["id"], tok)
            return meta.post(f"{igid}/media_publish", tok, creation_id=c["id"])["id"], kind
        except Exception as e:  # noqa: BLE001
            last = e
    raise last


def log_story(row, result, detail):
    new = not STORY_LOG.exists()
    with STORY_LOG.open("a", encoding="utf-8", newline="") as f:
        w = csv.writer(f, quoting=csv.QUOTE_ALL)
        if new:
            w.writerow(["time", "id", "account", "result", "detail"])
        w.writerow([f"{datetime.now(TPE):%Y-%m-%d %H:%M}", row["id"], row["account"], result, str(detail)[:200]])


def read():
    with QUEUE.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for k in ("retry", "trial", "collab"):
            r[k] = (r.get(k) or "").strip()
    return rows


def write(rows):
    with QUEUE.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, quoting=csv.QUOTE_ALL)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in FIELDS})


def check():
    lines = [f"檢查時間：{datetime.now(TPE):%Y-%m-%d %H:%M}（台北）"]
    try:
        perms = meta.get("me/permissions").get("data", [])
        ok = [p["permission"] for p in perms if p.get("status") == "granted"]
        lines.append("已授權：" + ", ".join(ok))
        lines.append("可以發 IG：" + ("是" if "instagram_content_publish" in ok else "否，缺 instagram_content_publish"))
        acc = accounts()
        need = sorted({r["account"] for r in read()})
        for a in need:
            lines.append(f"{a}：" + ("找得到" if a in acc else "找不到（粉專沒綁這個 IG 或權杖沒勾它）"))
    except Exception as e:  # noqa: BLE001
        lines.append(f"檢查失敗：{str(e)[:200]}")
    STATUS.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0


def already_posted(row, igid, tok, hours=6):
    """media_publish 回錯誤時 IG 常常其實已經發出（12/7 品牌 D18 被重發 3 次）。
    重試前先看這個帳號最近的貼文，文案開頭一樣、時間在 hours 小時內，就當成已發，回傳 id。"""
    want = " ".join((row.get("caption") or "").split())[:80]
    if not want:
        return None
    try:
        items = meta.get(f"{igid}/media", tok, fields="id,caption,timestamp", limit=10).get("data", [])
    except Exception:  # noqa: BLE001
        return None
    now = datetime.now(TPE)
    for it in items:
        cap = " ".join((it.get("caption") or "").split())[:80]
        try:
            ts = datetime.strptime(it.get("timestamp", ""), "%Y-%m-%dT%H:%M:%S%z")
        except ValueError:
            continue
        if cap == want and now - ts < timedelta(hours=hours):
            return it["id"]
    return None


def main():
    rows = read()
    now = datetime.now(TPE)
    due = []
    for r in rows:
        if r["status"] != "待發":
            continue
        try:  # 一列時間格式錯不能拖垮整個佇列（12/8 曾因 2027-01-12T21:00 全部卡住）
            at = datetime.strptime(r["publish_at"].strip().replace("T", " ")[:16], "%Y-%m-%d %H:%M").replace(tzinfo=TPE)
        except ValueError:
            print(f"略過時間格式錯誤的列：{r.get('id')} {r.get('publish_at')!r}")
            continue
        if at > now:
            continue
        if now - at > LATE:
            r["status"], r["note"] = "逾時", f"超過 3 小時沒發（{now:%m-%d %H:%M} 檢查），沒有自動補發"
            continue
        due.append(r)
    if due:
        acc = accounts()
        for r in due[:4]:
            if r["account"] not in acc:
                r["status"], r["note"] = "失敗", "找不到這個 IG 帳號" + f"（{'；'.join(meta.INFO + meta.DIAG)}；權杖實際對到：{'、'.join(acc) or '無'}）"
                continue
            igid, tok = acc[r["account"]]
            try:
                found = already_posted(r, igid, tok) if int(r.get("retry") or 0) > 0 else None
                r["post_id"] = found or publish(r, igid, tok)
                r["status"], r["note"] = "已發", f"{datetime.now(TPE):%m-%d %H:%M} 發出"
                if wants_story(r):
                    # 限動是附加的：失敗只記錄，不動主貼文的狀態
                    try:
                        sid, kind = story(r, igid, tok)
                        log_story(r, "已發", f"{kind} {sid}")
                    except Exception as e:  # noqa: BLE001
                        log_story(r, "失敗", e)
            except Exception as e:  # noqa: BLE001
                msg = str(e)
                if "media_publish" in msg:
                    time.sleep(20)
                    found = already_posted(r, igid, tok)
                    if found:
                        r["post_id"], r["status"] = found, "已發"
                        r["note"] = f"{datetime.now(TPE):%m-%d %H:%M} 發出（IG 回錯誤但其實已發，已對到貼文）"
                        print(f"{r['id']}：{r['status']} {r['note']}")
                        continue
                n = int(r.get("retry") or 0) + 1
                r["retry"] = str(n)
                stamp = f"{datetime.now(TPE):%m-%d %H:%M}"
                if is_transient(msg) and n < MAX_RETRY:
                    # 維持待發，下一輪自動再試
                    r["note"] = f"{stamp} 第 {n} 次暫時性失敗，保持待發：{msg}"[:200]
                else:
                    r["status"] = "失敗"
                    r["note"] = f"{stamp} 第 {n} 次失敗：{msg}"[:200]
            print(f"{r['id']}：{r['status']} {r['note']}")
    write(rows)
    return 0


if __name__ == "__main__":
    sys.exit(check() if "--check" in sys.argv else main())
