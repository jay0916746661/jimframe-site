"""排程器共用工具：CSV 讀寫（保留舊列不變）、時間解析、狀態報告輸出。"""
import csv
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
TPE = timezone(timedelta(hours=8))

PAGES_BASE = "https://jay0916746661.github.io/jimframe-site/"
DEFAULT_IG_QUEUE = ROOT / "tools" / "meta-poster" / "ig_queue.csv"
DEFAULT_FB_QUEUE = ROOT / "tools" / "meta-poster" / "fb_queue.csv"
DEFAULT_THREADS_QUEUE = ROOT / "tools" / "threads-poster" / "queue.csv"
DEFAULT_INBOX = ROOT / "social" / "inbox"
DEFAULT_MEDIA = ROOT / "social" / "media"
DEFAULT_STATUS = ROOT / "social" / "status" / "latest.md"
DEFAULT_SLOTS = HERE / "slots.csv"

IG_FIELDS = [
    "id", "account", "publish_at", "type", "media", "caption",
    "status", "post_id", "note", "retry", "trial", "collab",
]
THREADS_FIELDS = [
    "id", "account", "publish_at", "text", "image_url", "topic_tag",
    "status", "post_id", "note", "retry", "thread_group", "thread_seq",
]


def parse_dt(value):
    """解析 'YYYY-MM-DD HH:MM'（也相容 'T' 分隔）為台北時間 datetime，失敗回傳 None。"""
    s = (value or "").strip().replace("T", " ")[:16]
    if not s:
        return None
    try:
        return datetime.strptime(s, "%Y-%m-%d %H:%M").replace(tzinfo=TPE)
    except ValueError:
        return None


def read_csv(path, default_fields):
    """讀取 CSV，回傳 (fieldnames, rows)。檔案不存在時回傳 (list(default_fields), [])。"""
    p = Path(path)
    if not p.exists() or p.stat().st_size == 0:
        return list(default_fields), []
    with p.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fields = list(reader.fieldnames) if reader.fieldnames else list(default_fields)
        rows = list(reader)
    return fields, rows


def append_csv_rows(path, fieldnames, new_rows):
    """以 csv.QUOTE_ALL、UTF-8 附加新列到 CSV 尾端，確保舊列一字不變。"""
    if not new_rows:
        return
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    exists_nonempty = p.exists() and p.stat().st_size > 0
    if exists_nonempty:
        # 確認原檔結尾有換行，避免新列黏在最後一列後面
        with p.open("rb") as bf:
            bf.seek(-1, 2)
            ends_nl = bf.read(1) == b"\n"
        with p.open("a", encoding="utf-8", newline="") as f:
            if not ends_nl:
                f.write("\r\n")
            w = csv.DictWriter(f, fieldnames=fieldnames, quoting=csv.QUOTE_ALL)
            for r in new_rows:
                w.writerow({k: r.get(k, "") for k in fieldnames})
    else:
        with p.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fieldnames, quoting=csv.QUOTE_ALL)
            w.writeheader()
            for r in new_rows:
                w.writerow({k: r.get(k, "") for k in fieldnames})


def scan_inbox_remaining(inbox_dir):
    """列出收件匣裡尚未排程的 (account, ep_id) 清單。"""
    inbox = Path(inbox_dir)
    if not inbox.exists():
        return []
    out = []
    for acct_dir in sorted(inbox.iterdir()):
        if not acct_dir.is_dir() or acct_dir.name.startswith("."):
            continue
        for ep_dir in sorted(acct_dir.iterdir()):
            if not ep_dir.is_dir() or ep_dir.name.startswith("."):
                continue
            out.append((acct_dir.name, ep_dir.name))
    return out


def collect_failed_rows(ig_queue, threads_queue):
    """蒐集 IG 與 Threads 佇列裡狀態為「失敗」或「逾時」的列。"""
    bad = []
    for label, path in (("IG", ig_queue), ("Threads", threads_queue)):
        _, rows = read_csv(path, IG_FIELDS if label == "IG" else THREADS_FIELDS)
        for r in rows:
            st = (r.get("status") or "").strip()
            if st in ("失敗", "逾時"):
                note = " ".join((r.get("note") or "").split())[:100]
                bad.append((
                    label,
                    (r.get("id") or "").strip(),
                    (r.get("account") or "").strip(),
                    (r.get("publish_at") or "").strip(),
                    st,
                    note,
                ))
    return bad


def _compute_stock_markdown(root, ig_queue, threads_queue):
    """以跟 tools/stock/stock.py 相同的規則計算庫存表（不改寫 tools/stock/report.md）。"""
    today = datetime.now(TPE).date()
    target, warn, crit = 14, 10, 3

    def pending(path):
        out = {}
        p = Path(path)
        if not p.exists():
            return out
        with p.open(encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                if (r.get("status") or "").strip() != "待發" or not r.get("publish_at"):
                    continue
                acct = r["account"].strip().lstrip("@")
                day = r["publish_at"].strip()[:10]
                d = out.setdefault(acct, {"n": 0, "last": day})
                d["n"] += 1
                d["last"] = max(d["last"], day)
        return out

    q = {"IG": pending(ig_queue), "Threads": pending(threads_queue)}
    chans_path = Path(root) / "tools" / "stock" / "channels.csv"
    if not chans_path.exists():
        return "（找不到 tools/stock/channels.csv）\n"
    with chans_path.open(encoding="utf-8-sig", newline="") as f:
        chans = list(csv.DictReader(f))
    rows, need = [], []
    for c in chans:
        a = c["account"]
        dates = [
            d for d in (
                c.get("mbs_until"),
                q["IG"].get(a, {}).get("last"),
                q["Threads"].get(a, {}).get("last"),
            ) if d
        ]
        until = max(dates) if dates else today.isoformat()
        days = (datetime.strptime(until, "%Y-%m-%d").date() - today).days
        mark = "🔴" if days < crit else "⚠️" if days < warn else "✅"
        per_week = int(c["per_week"] or 7)
        short = max(0, target - days)
        eps = -(-short * per_week // 7)
        rows.append((
            days,
            f"| {mark} | {c['name']} | {until} | {days} 天 | "
            f"{q['IG'].get(a, {}).get('n', 0)} | {q['Threads'].get(a, {}).get('n', 0)} | "
            f"{eps or '—'} | {c.get('note', '')} |",
        ))
        if days < warn:
            need.append((days, f"{mark} {c['name']}：剩 {days} 天，補 {eps} 集到 14 天"))
    rows.sort()
    lines = [
        f"### 庫存水位 {today}",
        "",
        f"目標每個頻道排滿 {target} 天；剩不到 {warn} 天要補、不到 {crit} 天快斷檔。",
        "",
        "| | 頻道 | 排到 | 剩 | IG 佇列 | Threads 佇列 | 要補幾集 | 備註 |",
        "|---|---|---|---|---|---|---|---|",
    ]
    lines += [r for _, r in rows]
    lines += ["", "#### 要補的", ""] + ([f"- {n}" for _, n in sorted(need)] or ["- 全部都在 10 天以上 👍"])
    return "\n".join(lines) + "\n"


def render_stock_section(root, ig_queue, threads_queue):
    """取得庫存水位表。使用預設佇列時直接呼叫 tools/stock/stock.py，自訂路徑時就地計算。"""
    use_default = (
        Path(ig_queue).resolve() == DEFAULT_IG_QUEUE.resolve()
        and Path(threads_queue).resolve() == DEFAULT_THREADS_QUEUE.resolve()
    )
    stock_script = Path(root) / "tools" / "stock" / "stock.py"
    if use_default and stock_script.exists():
        res = subprocess.run(
            [sys.executable, str(stock_script)],
            cwd=str(root),
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode == 0 and res.stdout.strip():
            return res.stdout.strip() + "\n"
    return _compute_stock_markdown(root, ig_queue, threads_queue)


def write_status_report(
    status_path,
    source,
    scheduled=None,
    cleanup_summary=None,
    root=ROOT,
    ig_queue=DEFAULT_IG_QUEUE,
    threads_queue=DEFAULT_THREADS_QUEUE,
    inbox_dir=DEFAULT_INBOX,
):
    """覆寫 social/status/latest.md 狀態報告。"""
    now = datetime.now(TPE)
    lines = [
        f"# 排程狀態報告 {now:%Y-%m-%d %H:%M}（台北）",
        "",
        f"- 執行來源：`{source}`",
        "",
        "## 本次排程",
        "",
    ]
    if scheduled:
        lines.append("| 帳號 | 集數 | IG 輪播 | IG Reel | Threads 輪播 | Threads Reel |")
        lines.append("|---|---|---|---|---|---|")
        for item in scheduled:
            lines.append(
                f"| {item['account']} | {item['ep_id']} | "
                f"{item.get('ig_c') or '—'} | {item.get('ig_r') or '—'} | "
                f"{item.get('th_c') or '—'} | {item.get('th_r') or '—'} |"
            )
    else:
        lines.append("（本次無新排程）")

    lines += ["", "## 本次清理", ""]
    if cleanup_summary:
        lines.append(cleanup_summary.strip())
    else:
        lines.append("（本次未執行清理）")

    lines += ["", "## 庫存水位", "", render_stock_section(root, ig_queue, threads_queue).rstrip()]

    remaining = scan_inbox_remaining(inbox_dir)
    lines += ["", "## 收件匣剩餘", ""]
    if remaining:
        for acct, ep_id in remaining:
            lines.append(f"- `{acct}/{ep_id}`")
    else:
        lines.append("（收件匣已清空）")

    bad = collect_failed_rows(ig_queue, threads_queue)
    lines += ["", f"## 失敗／逾時列（共 {len(bad)} 筆）", ""]
    if bad:
        lines.append("| 佇列 | id | 帳號 | 預定時間 | 狀態 | 備註 |")
        lines.append("|---|---|---|---|---|---|")
        for label, rid, acct, pat, st, note in bad:
            safe_note = note.replace("|", "\\|")
            lines.append(f"| {label} | {rid} | {acct} | {pat} | {st} | {safe_note} |")
    else:
        lines.append("（沒有失敗或逾時列 👍）")

    out_path = Path(status_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out_path
