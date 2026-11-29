"""Threads 數據（只讀）：每個帳號的粉絲數＋最近 50 則的 views／likes／replies／reposts／quotes。

token 從 THREADS_TOKENS（以及 _EXTRA／_DRINK／_PERFUME）讀，每行 帳號=token，不寫進任何檔案。
權限不足的帳號只記下來（要補什麼權限），不會讓整個流程失敗。
輸出：social/insights/threads_YYYYMMDD.csv、social/insights/threads_summary.md
"""
import csv
import io
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

API = "https://graph.threads.net/v1.0"
TPE = timezone(timedelta(hours=8))
OUT = Path(__file__).resolve().parents[2] / "social" / "insights"
POST_LIMIT = 50
METRICS = ["views", "likes", "replies", "reposts", "quotes"]
COLUMNS = ["date", "account", "followers_count", "post_id", "timestamp", "media_type",
           "permalink", "text", *METRICS, "note"]
TOKEN_ENVS = ("THREADS_TOKENS", "THREADS_TOKENS_EXTRA", "THREADS_TOKENS_DRINK", "THREADS_TOKENS_PERFUME")


def load_tokens():
    tokens = {}
    raw = "\n".join(os.environ.get(k, "") for k in TOKEN_ENVS)
    for line in raw.splitlines():
        if "=" in line:
            acct, tok = line.strip().split("=", 1)
            if acct.strip() and tok.strip() and tok.strip() not in tokens.values():
                tokens[acct.strip().lstrip("@")] = tok.strip()
    return tokens


def get(path, token, **params):
    params["access_token"] = token
    r = requests.get(f"{API}/{path}", params=params, timeout=60)
    try:
        body = r.json()
    except ValueError:
        body = {"raw": r.text[:200]}
    if r.status_code != 200 or "error" in body:
        err = body.get("error", {}) if isinstance(body, dict) else {}
        raise RuntimeError(f"HTTP {r.status_code}: {err.get('message') or body}"[:240])
    return body


def perm_hint(msg):
    m = msg.lower()
    if "threads_manage_insights" in m or ("insight" in m and "permission" in m):
        return "缺 threads_manage_insights（產生權杖時要勾「洞察報告」）"
    if "permission" in m or "#10" in m or "(#200)" in m or "oauth" in m:
        return "權限不足：產生權杖時要勾 threads_basic＋threads_manage_insights"
    if "expired" in m or "session has" in m or "invalid" in m:
        return "權杖過期或無效：要重新產生"
    return ""


def insights_of(acct_name, token, followers, notes):
    rows = []
    try:
        posts = get("me/threads", token, fields="id,timestamp,media_type,permalink,text",
                    limit=POST_LIMIT).get("data") or []
    except RuntimeError as e:
        notes.append((acct_name, "讀不到貼文", str(e), perm_hint(str(e))))
        return rows
    blocked = ""
    for p in posts[:POST_LIMIT]:
        row = {"account": acct_name, "followers_count": followers, "post_id": p.get("id", ""),
               "timestamp": p.get("timestamp", ""), "media_type": p.get("media_type", ""),
               "permalink": p.get("permalink", ""),
               "text": (p.get("text") or "").replace("\n", " ")[:60], "note": ""}
        if blocked:
            row["note"] = blocked
        else:
            try:
                body = get(f"{p['id']}/insights", token, metric=",".join(METRICS))
                for item in body.get("data") or []:
                    vals = item.get("values") or [{}]
                    v = vals[0].get("value") if vals else None
                    if v is None:
                        v = (item.get("total_value") or {}).get("value")
                    row[item.get("name")] = v
            except RuntimeError as e:
                hint = perm_hint(str(e))
                row["note"] = hint or str(e)[:120]
                if hint:
                    blocked = hint
                    notes.append((acct_name, "讀不到單則數據", str(e), hint))
        rows.append(row)
    return rows


def followers_of(acct_name, token, notes):
    try:
        body = get("me/threads_insights", token, metric="followers_count")
        for item in body.get("data") or []:
            if item.get("name") == "followers_count":
                return (item.get("total_value") or {}).get("value")
    except RuntimeError as e:
        notes.append((acct_name, "讀不到粉絲數", str(e), perm_hint(str(e))))
    return None


def num(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return None


def render(now, accounts, notes, csv_name):
    lines = [f"### Threads 數據（{now:%Y-%m-%d}）", "",
             f"每個帳號最近 {POST_LIMIT} 則。資料檔：`{csv_name}`。", ""]
    if accounts:
        lines += ["| 帳號 | 粉絲 | 則數 | 觀看中位 | 觀看最高 | 讚合計 | 回覆合計 | 轉發＋引用 |",
                  "|---|---|---|---|---|---|---|---|"]
        for name, fc, rows in sorted(accounts, key=lambda a: -(num(a[1]) or 0)):
            views = sorted(v for v in (num(r.get("views")) for r in rows) if v is not None)
            med = views[len(views) // 2] if views else None
            tot = lambda k: sum(num(r.get(k)) or 0 for r in rows)  # noqa: E731
            lines.append(f"| {name} | {fc if fc is not None else '—'} | {len(rows)} | "
                         f"{med if med is not None else '—'} | {views[-1] if views else '—'} | "
                         f"{tot('likes')} | {tot('replies')} | {tot('reposts') + tot('quotes')} |")
    if notes:
        lines += ["", "**權限或讀取問題（不影響其他帳號）**", ""]
        seen = set()
        for name, what, _err, hint in notes:
            key = (name, what)
            if key in seen:
                continue
            seen.add(key)
            lines.append(f"- {name}：{what}{'，' + hint if hint else ''}")
    return "\n".join(lines) + "\n"


def main():
    tokens = load_tokens()
    if not tokens:
        print("沒有 THREADS_TOKENS，跳過")
        return 0
    now = datetime.now(TPE)
    OUT.mkdir(parents=True, exist_ok=True)
    all_rows, accounts, notes = [], [], []
    for label, tok in tokens.items():
        try:
            name = get("me", tok, fields="username").get("username") or label
        except RuntimeError as e:
            notes.append((label, "權杖無法使用", str(e), perm_hint(str(e)) or "權杖過期或無效：要重新產生"))
            continue
        fc = followers_of(name, tok, notes)
        rows = insights_of(name, tok, fc, notes)
        for r in rows:
            r["date"] = f"{now:%Y-%m-%d}"
        all_rows += rows
        accounts.append((name, fc, rows))
        print(f"{name}：粉絲 {fc}，{len(rows)} 則", flush=True)
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=COLUMNS, lineterminator="\n", extrasaction="ignore")
    w.writeheader()
    w.writerows(all_rows)
    text = buf.getvalue()
    md = render(now, accounts, notes, f"threads_{now:%Y%m%d}.csv")
    for t in tokens.values():
        text, md = text.replace(t, "***"), md.replace(t, "***")
    (OUT / f"threads_{now:%Y%m%d}.csv").write_bytes(text.encode("utf-8-sig"))
    (OUT / "threads_summary.md").write_text(md, encoding="utf-8")
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
