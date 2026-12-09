"""試驗片 72 小時自動對照工具。

從 tools/meta-poster/ig_queue.csv 找出已發（有 post_id）、發出滿 72 小時、
還沒比對過的試驗片（trial=SS_PERFORMANCE 且 id 結尾 -t 或 -exp-t），
比對正片與試驗片的觀看數與分享數，結果寫入 social/insights/trial_results.csv。
若試驗片觀看或分享 >= 正片 1.5 倍，開 GitHub Issue 提醒 Jim 手動刪正片。

用法：
    python tools/meta-poster/trial_compare.py
    python tools/meta-poster/trial_compare.py --dry-run
"""
import argparse
import csv
import io
import json
import os
import pathlib
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

HERE = pathlib.Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import ig_insights  # noqa: E402
import meta  # noqa: E402

TPE = timezone(timedelta(hours=8))
ROOT = HERE.parents[1]
QUEUE_CSV = HERE / "ig_queue.csv"
COFFEE_LOG_CSV = HERE / "trial_log_coffee.csv"
ART_LOG_CSV = ROOT / "social" / "insights" / "art101_試驗片對照_第1批.csv"
RESULTS_CSV = ROOT / "social" / "insights" / "trial_results.csv"

MIN_AGE = timedelta(hours=72)
WIN_RATIO = 1.5
GITHUB_API = "https://api.github.com"

RESULT_COLUMNS = [
    "帳號",
    "正片 id",
    "試驗 id",
    "正片觀看",
    "試驗觀看",
    "正片分享",
    "試驗分享",
    "倍數",
    "判定",
    "比對時間",
]

VERDICT_WIN = "試驗勝，建議刪正片"
VERDICT_KEEP = "正片保留"
VERDICT_UNMATCHED = "配不到"


def parse_publish_at(raw):
    """解析 ig_queue.csv 的 publish_at（台北時間 UTC+8）。"""
    text = (raw or "").strip()
    if not text:
        return None
    for fmt in ("%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S", "%Y/%m/%d %H:%M"):
        try:
            return datetime.strptime(text, fmt).replace(tzinfo=TPE)
        except ValueError:
            continue
    try:
        dt = datetime.fromisoformat(text)
        return dt if dt.tzinfo else dt.replace(tzinfo=TPE)
    except ValueError:
        return None


def is_trial_id(row_id):
    rid = (row_id or "").strip()
    return rid.endswith("-exp-t") or rid.endswith("-t")


def strip_trial_suffix(trial_id):
    rid = (trial_id or "").strip()
    if rid.endswith("-exp-t"):
        return rid[: -len("-exp-t")]
    if rid.endswith("-t"):
        return rid[: -len("-t")]
    return rid


def load_queue(path=QUEUE_CSV):
    if not pathlib.Path(path).exists():
        return []
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def load_manual_pairs(coffee_log=COFFEE_LOG_CSV, art_log=ART_LOG_CSV):
    """從兩份既有手動對照表讀取 trial_id -> official_id 對照。"""
    pairs = {}
    coffee_path = pathlib.Path(coffee_log)
    if coffee_path.exists():
        with open(coffee_path, encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                tid = (row.get("trial_id") or "").strip()
                oid = (row.get("official_id") or "").strip()
                if tid and oid:
                    pairs[tid] = oid

    art_path = pathlib.Path(art_log)
    if art_path.exists():
        with open(art_path, encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                tid = (row.get("試驗id") or "").strip()
                oid = (row.get("正片id") or "").strip()
                if tid and oid:
                    pairs[tid] = oid
    return pairs


def load_existing_results(path=RESULTS_CSV):
    p = pathlib.Path(path)
    if not p.exists():
        return []
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def compared_keys(existing_rows):
    """已比對過的 (帳號, 試驗 id) 集合。"""
    keys = set()
    for row in existing_rows:
        acct = (row.get("帳號") or "").strip().casefold()
        tid = (row.get("試驗 id") or "").strip()
        if acct and tid:
            keys.add((acct, tid))
    return keys


def find_eligible_trials(queue_rows, existing_rows, now):
    """找出已發（有 post_id）、滿 72 小時、尚未比對過的試驗片。"""
    done = compared_keys(existing_rows)
    seen = set()
    eligible = []
    for row in queue_rows:
        tid = (row.get("id") or "").strip()
        acct = (row.get("account") or "").strip()
        trial_flag = (row.get("trial") or "").strip().upper()
        post_id = (row.get("post_id") or "").strip()
        if trial_flag != "SS_PERFORMANCE":
            continue
        if not is_trial_id(tid):
            continue
        if not post_id:
            continue
        pub_dt = parse_publish_at(row.get("publish_at"))
        if pub_dt is None or (now - pub_dt) < MIN_AGE:
            continue
        key = (acct.casefold(), tid)
        if key in done or key in seen:
            continue
        seen.add(key)
        eligible.append(row)
    return eligible


def build_account_index(queue_rows):
    """建立 account(casefold) -> {id: row} 索引，優先保留有 post_id 的列。"""
    index = {}
    for row in queue_rows:
        acct = (row.get("account") or "").strip().casefold()
        rid = (row.get("id") or "").strip()
        if not acct or not rid:
            continue
        bucket = index.setdefault(acct, {})
        prev = bucket.get(rid)
        if prev is None or (not (prev.get("post_id") or "").strip() and (row.get("post_id") or "").strip()):
            bucket[rid] = row
    return index


def match_official_row(trial_row, account_index, manual_pairs):
    """配對正片：先查手動對照表，再用去掉 -t／-exp-t 後的 id（含 -r）同帳號精確比對，配不到不猜。"""
    tid = (trial_row.get("id") or "").strip()
    acct_key = (trial_row.get("account") or "").strip().casefold()
    acct_rows = account_index.get(acct_key) or {}

    if tid in manual_pairs:
        oid = manual_pairs[tid]
        cand = acct_rows.get(oid)
        if cand and (cand.get("post_id") or "").strip():
            return cand
        return None

    base = strip_trial_suffix(tid)
    for candidate_id in (base, f"{base}-r"):
        if candidate_id == tid:
            continue
        cand = acct_rows.get(candidate_id)
        if cand and (cand.get("post_id") or "").strip():
            return cand
    return None


def parse_int(val):
    if val is None or val == "":
        return None
    try:
        return int(val)
    except (TypeError, ValueError):
        try:
            return int(float(val))
        except (TypeError, ValueError):
            return None


def evaluate_pair(official_views, trial_views, official_shares, trial_shares):
    """依規則計算倍數與判定：試驗觀看或分享 >= 正片 1.5 倍則勝出。"""
    ratios = []
    if official_views is not None and trial_views is not None and official_views > 0:
        ratios.append(trial_views / official_views)
    if official_shares is not None and trial_shares is not None and official_shares > 0:
        ratios.append(trial_shares / official_shares)

    if not ratios:
        return "", VERDICT_KEEP

    best = max(ratios)
    ratio_str = f"{best:.2f}x"
    verdict = VERDICT_WIN if best >= WIN_RATIO else VERDICT_KEEP
    return ratio_str, verdict


def fetch_media_stats(graph, media_id, token, secrets):
    """沿用 ig_insights.py 的抓法取得單一貼文的觀看數、分享數與連結。"""
    permalink = ""
    try:
        info = graph.get(str(media_id), token, fields="id,permalink")
        permalink = info.get("permalink") or ""
    except Exception:  # noqa: BLE001
        permalink = ""

    metrics, _skipped = ig_insights.fetch_batch(
        graph, str(media_id), token, ["views", "shares"], secrets
    )
    views = ig_insights.view_number(metrics)
    if views is None:
        plays_metrics, _ = ig_insights.fetch_batch(
            graph, str(media_id), token, ["plays"], secrets
        )
        views = ig_insights.view_number(plays_metrics)
    shares = parse_int(metrics.get("shares"))
    return views, shares, permalink


def load_account_tokens(graph, user_token, secrets):
    """沿用 ig_insights.load_pages／ig_from_pages 取得各 IG 帳號的存取權杖。"""
    pages, _note = ig_insights.load_pages(graph, user_token)
    sources = ig_insights.ig_from_pages(pages)
    tokens = {}
    for src in sources:
        tok = src.get("token") or user_token
        ig_insights.remember(secrets, tok)
        uname = (src.get("username") or "").strip().casefold()
        if uname:
            tokens[uname] = tok
    return tokens


def write_results_csv(path, rows, secrets):
    p = pathlib.Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=RESULT_COLUMNS, lineterminator="\n")
    writer.writeheader()
    for row in rows:
        clean = {col: ig_insights.scrub(row.get(col, ""), secrets) for col in RESULT_COLUMNS}
        writer.writerow(clean)
    text = ig_insights.scrub(buf.getvalue(), secrets)
    p.write_bytes(text.encode("utf-8-sig"))


def github_api_call(method, path, token, data=None):
    req = urllib.request.Request(
        GITHUB_API + path,
        method=method,
        data=json.dumps(data).encode("utf-8") if data is not None else None,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        body = resp.read()
        return json.loads(body) if body else {}


def find_existing_issue(repo, title, gh_token, api_call=github_api_call):
    """檢查 open 與 closed Issue，避免同一對重複開 Issue。"""
    for page in range(1, 5):
        items = api_call("GET", f"/repos/{repo}/issues?state=all&per_page=100&page={page}", gh_token)
        for item in items:
            if item.get("title") == title and "pull_request" not in item:
                return item
        if len(items) < 100:
            break
    return None


def build_issue_title(account, trial_id):
    return f"試驗片勝出：{account} {trial_id}"


def build_issue_body(result_row, official_link, trial_link, notify_user=""):
    lines = []
    if notify_user:
        lines.extend([f"@{notify_user}", ""])
    lines.extend([
        f"帳號：`{result_row['帳號']}`",
        f"比對時間：{result_row['比對時間']}（台北時間）",
        "",
        "| 版本 | ID | 觀看 | 分享 | 連結 |",
        "|---|---|---:|---:|---|",
        f"| 正片 | `{result_row['正片 id']}` | {result_row['正片觀看']} | {result_row['正片分享']} | {official_link or '（無法取得連結）'} |",
        f"| 試驗片 | `{result_row['試驗 id']}` | {result_row['試驗觀看']} | {result_row['試驗分享']} | {trial_link or '（無法取得連結）'} |",
        "",
        f"最高倍數：**{result_row['倍數']}**（判定：{result_row['判定']}）",
        "",
        "試驗片觀看或分享已達正片 1.5 倍以上，請手動刪除正片（Instagram API 無法刪文）。",
    ])
    return "\n".join(lines) + "\n"


def open_win_issue(result_row, official_link, trial_link, secrets, dry_run=False, api_call=github_api_call):
    title = build_issue_title(result_row["帳號"], result_row["試驗 id"])
    repo = os.environ.get("GITHUB_REPOSITORY", "").strip()
    gh_token = os.environ.get("GITHUB_TOKEN", "").strip()
    notify_user = os.environ.get("NOTIFY_USER", "").strip() or (repo.split("/")[0] if "/" in repo else "")
    body = ig_insights.scrub(build_issue_body(result_row, official_link, trial_link, notify_user), secrets)

    if dry_run:
        print(f"[dry-run] 預計開 Issue：{title}", flush=True)
        return False

    if not gh_token or not repo:
        print(f"沒有 GITHUB_TOKEN／GITHUB_REPOSITORY，跳過開 Issue：{title}", flush=True)
        return False

    try:
        existing = find_existing_issue(repo, title, gh_token, api_call=api_call)
        if existing:
            print(f"Issue 已存在（#{existing.get('number')}），不重複開：{title}", flush=True)
            return False
        created = api_call("POST", f"/repos/{repo}/issues", gh_token, {"title": title, "body": body})
        print(f"已開 Issue #{created.get('number')}：{title}", flush=True)
        return True
    except Exception as exc:  # noqa: BLE001
        print(f"開 Issue 失敗（不影響 CSV）：{ig_insights.shorten(ig_insights.scrub(exc, secrets))}", file=sys.stderr)
        return False


def run_compare(
    graph,
    user_token,
    now,
    queue_path=QUEUE_CSV,
    coffee_log=COFFEE_LOG_CSV,
    art_log=ART_LOG_CSV,
    results_path=RESULTS_CSV,
    dry_run=False,
    api_call=github_api_call,
):
    secrets = set()
    ig_insights.remember(secrets, user_token)
    ig_insights.remember(secrets, os.environ.get("GITHUB_TOKEN", "").strip())

    queue_rows = load_queue(queue_path)
    manual_pairs = load_manual_pairs(coffee_log, art_log)
    existing_rows = load_existing_results(results_path)
    eligible = find_eligible_trials(queue_rows, existing_rows, now)

    if not user_token:
        print(
            f"沒有 token（META_USER_TOKEN 是空的），無法查詢 IG 數據；"
            f"目前有 {len(eligible)} 筆滿 72 小時待比對試驗片，正常結束。",
            flush=True,
        )
        return 0, []

    if not eligible:
        print("沒有滿 72 小時且尚未比對的試驗片。", flush=True)
        return 0, []

    account_index = build_account_index(queue_rows)
    account_tokens = load_account_tokens(graph, user_token, secrets)
    compare_time = now.strftime("%Y-%m-%d %H:%M")

    new_rows = []
    win_items = []
    for trial_row in eligible:
        acct = (trial_row.get("account") or "").strip()
        tid = (trial_row.get("id") or "").strip()
        official_row = match_official_row(trial_row, account_index, manual_pairs)

        if official_row is None:
            row = {
                "帳號": acct,
                "正片 id": "",
                "試驗 id": tid,
                "正片觀看": "",
                "試驗觀看": "",
                "正片分享": "",
                "試驗分享": "",
                "倍數": "",
                "判定": VERDICT_UNMATCHED,
                "比對時間": compare_time,
            }
            new_rows.append(row)
            print(f"{acct} | {tid} -> {VERDICT_UNMATCHED}", flush=True)
            continue

        oid = (official_row.get("id") or "").strip()
        tok = account_tokens.get(acct.casefold()) or user_token
        try:
            o_views, o_shares, o_link = fetch_media_stats(graph, official_row["post_id"].strip(), tok, secrets)
            t_views, t_shares, t_link = fetch_media_stats(graph, trial_row["post_id"].strip(), tok, secrets)
        except Exception as exc:  # noqa: BLE001
            msg = ig_insights.shorten(ig_insights.scrub(exc, secrets))
            print(f"{acct} | {tid} 抓取數據失敗，略過待下次重試：{msg}", file=sys.stderr)
            continue

        if o_views is None and t_views is None and o_shares is None and t_shares is None:
            print(f"{acct} | {tid} 無法取得觀看與分享數據，略過待下次重試。", file=sys.stderr)
            continue

        ratio_str, verdict = evaluate_pair(o_views, t_views, o_shares, t_shares)
        row = {
            "帳號": acct,
            "正片 id": oid,
            "試驗 id": tid,
            "正片觀看": "" if o_views is None else str(o_views),
            "試驗觀看": "" if t_views is None else str(t_views),
            "正片分享": "" if o_shares is None else str(o_shares),
            "試驗分享": "" if t_shares is None else str(t_shares),
            "倍數": ratio_str,
            "判定": verdict,
            "比對時間": compare_time,
        }
        new_rows.append(row)
        print(
            f"{acct} | 正片 {oid}（觀看 {row['正片觀看'] or '-'}／分享 {row['正片分享'] or '-'}）"
            f" vs 試驗 {tid}（觀看 {row['試驗觀看'] or '-'}／分享 {row['試驗分享'] or '-'}）"
            f" -> {ratio_str or '-'} {verdict}",
            flush=True,
        )
        if verdict == VERDICT_WIN:
            win_items.append((row, o_link, t_link))

    if new_rows:
        if dry_run:
            print(f"[dry-run] 共 {len(new_rows)} 筆結果，不寫入 {results_path}", flush=True)
        else:
            write_results_csv(results_path, existing_rows + new_rows, secrets)
            print(f"已寫入 {len(new_rows)} 筆至 {results_path}", flush=True)

    for row, o_link, t_link in win_items:
        open_win_issue(row, o_link, t_link, secrets, dry_run=dry_run, api_call=api_call)

    return 0, new_rows


def main(argv=None):
    parser = argparse.ArgumentParser(description="試驗片 72 小時自動對照（唯讀 IG API）")
    parser.add_argument("--dry-run", action="store_true", help="只印結果，不寫檔、不開 Issue")
    args = parser.parse_args(argv)

    user_token = meta.TOKEN or os.environ.get("META_USER_TOKEN", "").strip()
    if user_token:
        ig_insights.guard_get_only()
    now = datetime.now(TPE)
    code, _rows = run_compare(
        ig_insights.RealGraph(),
        user_token,
        now,
        dry_run=args.dry_run,
    )
    return code


if __name__ == "__main__":
    sys.exit(main())
