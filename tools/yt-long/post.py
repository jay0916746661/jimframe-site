#!/usr/bin/env python3
"""YouTube 長片上片（只在 free-tts-night 分支、改 tools/yt-long/run.txt 才跑；程式取自 tools/yt-poster/poster.py）

讀 tools/yt-poster/yt_queue.csv，把「狀態=待發」且時間已到的列上傳到對應頻道。
欄位：id,頻道,時間,檔案,標題,說明,標籤,公開,狀態,影片ID,備註
  頻道 = channels.csv 的代號（例 camerakong）
  時間 = 台北時間 2026-12-02 18:00
  檔案 = repo 內路徑（例 social/media/camerakong/a01/reel.mp4）
  公開 = public / unlisted / private（專案沒過稽核前，YouTube 一律鎖成 private）
需要的 Secrets：
  YT_CLIENT_JSON      下載的 client_secret JSON 全文
  YT_TOKEN_<代號大寫>  auth.py 拿到的 refresh token
參數：--check 只驗證每個頻道的 token 抓不抓得到頻道，不上傳。
"""
import csv
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
QUEUE = HERE / "queue.csv"
CHANNELS = ROOT / "tools/yt-poster/channels.csv"
TPE = timezone(timedelta(hours=8))
MAX_PER_RUN = 20  # 每天上限 100 支，每小時最多 20 支保險


def client():
    info = json.loads(os.environ["YT_CLIENT_JSON"])
    return info.get("installed") or info.get("web")


def service(key):
    tok = os.environ.get(f"YT_TOKEN_{key.upper()}")
    if not tok:
        return None
    c = client()
    creds = Credentials(
        None,
        refresh_token=tok,
        token_uri=c["token_uri"],
        client_id=c["client_id"],
        client_secret=c["client_secret"],
    )
    return build("youtube", "v3", credentials=creds, cache_discovery=False)


def check():
    ok = True
    for row in csv.DictReader(CHANNELS.open(encoding="utf-8")):
        key = row["代號"]
        yt = service(key)
        if not yt:
            print(f"[缺金鑰] {key}（{row['名稱']}）")
            continue
        try:
            ch = yt.channels().list(part="snippet", mine=True).execute()["items"][0]
            mark = "OK" if ch["id"] == row["頻道ID"] or not row["頻道ID"] else "頻道不符"
            print(f"[{mark}] {key} → {ch['snippet']['title']} {ch['id']}")
            ok &= mark == "OK"
        except Exception as e:  # noqa: BLE001
            ok = False
            print(f"[錯誤] {key}: {e}")
    sys.exit(0 if ok else 1)


def due_rows(rows):
    now = datetime.now(TPE)
    out = []
    for r in rows:
        if r["狀態"] != "待發":
            continue
        when = datetime.strptime(r["時間"], "%Y-%m-%d %H:%M").replace(tzinfo=TPE)
        if when <= now:
            out.append(r)
    return out[:MAX_PER_RUN]


def list_due():
    rows = list(csv.DictReader(QUEUE.open(encoding="utf-8")))
    for r in due_rows(rows):
        print(r["檔案"])
        if "yt_long/" in r["檔案"]:
            print(r["檔案"].rsplit(".", 1)[0] + "_thumb.jpg")


def run():
    rows = list(csv.DictReader(QUEUE.open(encoding="utf-8")))
    fields = list(rows[0].keys()) if rows else []
    now = datetime.now(TPE)
    done = 0
    for r in rows:
        if r["狀態"] != "待發" or done >= MAX_PER_RUN:
            continue
        when = datetime.strptime(r["時間"], "%Y-%m-%d %H:%M").replace(tzinfo=TPE)
        sched = r["公開"] == "預約"  # 先傳成 private，由 YouTube 到時間自動公開
        if when > now and not sched:
            continue
        yt = service(r["頻道"])
        if not yt:
            r["備註"] = "缺金鑰"
            continue
        f = ROOT / r["檔案"]
        if not f.exists():
            r["狀態"], r["備註"] = "失敗", f"找不到檔案 {r['檔案']}"
            continue
        body = {
            "snippet": {
                "title": r["標題"][:100],
                "description": r["說明"],
                "tags": [t for t in r["標籤"].split("|") if t],
                "categoryId": "27",  # 教育
                "defaultLanguage": "zh-Hant",
            },
            "status": {
                "privacyStatus": "private" if sched else (r["公開"] or "public"),
                **({"publishAt": when.isoformat()} if sched else {}),
                "selfDeclaredMadeForKids": False,
            },
        }
        try:
            req = yt.videos().insert(
                part="snippet,status",
                body=body,
                media_body=MediaFileUpload(str(f), chunksize=-1, resumable=True),
            )
            res = None
            while res is None:
                _, res = req.next_chunk()
            r["狀態"], r["影片ID"] = ("已預約" if sched else "已發"), res["id"]
            r["備註"] = f"{now:%m-%d %H:%M} 上傳；狀態 {res['status']['privacyStatus']}；公開時間 {res['status'].get('publishAt', '-')}"
            print(f"[已發] {r['id']} → https://youtu.be/{res['id']}")
            thumb = f.with_name(f.stem + "_thumb.jpg")  # 長片縮圖（選用）：同名加 _thumb.jpg
            if thumb.exists():
                try:
                    yt.thumbnails().set(videoId=res["id"], media_body=MediaFileUpload(str(thumb))).execute()
                    r["備註"] += "；縮圖已設"
                except Exception as e:  # noqa: BLE001
                    r["備註"] += "；縮圖沒設成"
                    print(f"[縮圖失敗] {r['id']}: {str(e)[:200]}")
            done += 1
        except Exception as e:  # noqa: BLE001
            msg = str(e)
            if "quotaExceeded" in msg or "uploadLimitExceeded" in msg:
                print("今天配額用完，剩下的下次再跑")
                break
            r["狀態"], r["備註"] = "失敗", msg[:200]
            print(f"[失敗] {r['id']}: {msg[:200]}")
    if fields:
        with QUEUE.open("w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=fields)
            w.writeheader()
            w.writerows(rows)
    print(f"本次上傳 {done} 支")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    elif "--list-due" in sys.argv:
        list_due()
    else:
        run()
