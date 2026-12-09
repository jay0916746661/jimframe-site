"""發後清理：刪除 social/media/ 裡只被「已發」列引用且發出超過 7 天的素材。

用法：
  python3 tools/scheduler/cleanup.py            # 預設 --dry-run，只列出會刪哪些，不刪檔
  python3 tools/scheduler/cleanup.py --apply    # 真的刪檔並更新 social/status/latest.md

規則：
- 一個檔案必須「至少被佇列引用一次」、「所有引用它的列狀態皆為『已發』」、「最後一次發出的時間超過 7 天」才會刪。
- 被任何「待發」「失敗」「逾時」（或任何非「已發」）列引用的檔案絕對不刪。
- 沒被任何列引用的檔案只列出來，不刪。
"""
import argparse
import csv
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

from common import (
    DEFAULT_FB_QUEUE,
    DEFAULT_IG_QUEUE,
    DEFAULT_INBOX,
    DEFAULT_MEDIA,
    DEFAULT_STATUS,
    DEFAULT_THREADS_QUEUE,
    ROOT,
    TPE,
    parse_dt,
    write_status_report,
)

GRACE_DAYS = 7
KEEP_NAMES = {"README.md", ".gitkeep"}
URL_PREFIX = re.compile(
    r"^https://(jay0916746661\.github\.io/jimframe-site"
    r"|raw\.githubusercontent\.com/jay0916746661/jimframe-site/(refs/heads/)?main)/"
)


def collect_refs(ig_queue, fb_queue, threads_queue):
    """回傳 { 'social/media/...': [(status, datetime | None), ...] }"""
    specs = [
        (Path(ig_queue), "media", None),
        (Path(fb_queue), "media", None),
        (Path(threads_queue), "image_url", "|"),
    ]
    out = {}
    for qpath, col, sep in specs:
        if not qpath.exists():
            continue
        with qpath.open("r", encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                status = (r.get("status") or "").strip()
                dt = parse_dt(r.get("publish_at"))
                raw = r.get(col) or ""
                parts = raw.split(sep) if sep is not None else raw.split()
                for item in parts:
                    p = URL_PREFIX.sub("", item.strip()).split("?")[0]
                    if p.startswith("social/media/"):
                        out.setdefault(p, []).append((status, dt))
    return out


def build_parser():
    p = argparse.ArgumentParser(description="發後素材清理（只刪已發超過 7 天的檔案）")
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="只列出會刪哪些檔，不真的刪（預設）")
    mode.add_argument("--apply", action="store_true", help="真的刪除檔案並更新狀態報告")
    p.add_argument("--days", type=int, default=GRACE_DAYS, help="發出滿幾天後才可刪除（預設 7）")
    p.add_argument("--media-dir", type=Path, default=DEFAULT_MEDIA, help="素材目錄（預設 social/media）")
    p.add_argument("--ig-queue", type=Path, default=DEFAULT_IG_QUEUE, help="IG 佇列 CSV 路徑")
    p.add_argument("--fb-queue", type=Path, default=DEFAULT_FB_QUEUE, help="FB 佇列 CSV 路徑")
    p.add_argument("--threads-queue", type=Path, default=DEFAULT_THREADS_QUEUE, help="Threads 佇列 CSV 路徑")
    p.add_argument("--inbox", type=Path, default=DEFAULT_INBOX, help="收件匣路徑（寫狀態報告用）")
    p.add_argument("--status-file", type=Path, default=DEFAULT_STATUS, help="狀態報告輸出路徑")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    apply = args.apply
    cutoff = datetime.now(TPE) - timedelta(days=args.days)
    media_dir = Path(args.media_dir)

    refs = collect_refs(args.ig_queue, args.fb_queue, args.threads_queue)

    delete_list = []
    orphan_list = []
    kept_bytes = 0
    total_before_bytes = 0

    if media_dir.exists():
        for f in sorted(media_dir.rglob("*")):
            if not f.is_file() or f.name in KEEP_NAMES:
                continue
            size = f.stat().st_size
            total_before_bytes += size
            rel = "social/media/" + f.relative_to(media_dir).as_posix()
            rows = refs.get(rel)
            if not rows:
                orphan_list.append((f, rel, size))
                kept_bytes += size
                continue
            all_sent = all(status == "已發" for status, _ in rows)
            all_dated = all(dt is not None for _, dt in rows)
            if all_sent and all_dated and max(dt for _, dt in rows) <= cutoff:
                delete_list.append((f, rel, size))
            else:
                kept_bytes += size

    freed_bytes = sum(s for _, _, s in delete_list)
    freed_mb = freed_bytes / (1024 * 1024)
    total_after_mb = (total_before_bytes - freed_bytes) / (1024 * 1024) if apply else total_before_bytes / (1024 * 1024)
    total_before_mb = total_before_bytes / (1024 * 1024)

    verb = "刪除" if apply else "預計刪除"
    print(f"{verb}：{len(delete_list)} 個檔、釋出 {freed_mb:.2f} MB")
    for _, rel, size in delete_list[:30]:
        print(f"  [可刪] {rel} ({size / (1024 * 1024):.2f} MB)")
    if len(delete_list) > 30:
        print(f"  …其餘 {len(delete_list) - 30} 個檔省略")

    if orphan_list:
        orphan_mb = sum(s for _, _, s in orphan_list) / (1024 * 1024)
        print(f"未被引用的孤兒檔（不刪，僅列出）：{len(orphan_list)} 個檔、{orphan_mb:.2f} MB")
        for _, rel, _ in orphan_list[:30]:
            print(f"  [孤兒] {rel}")
        if len(orphan_list) > 30:
            print(f"  …其餘 {len(orphan_list) - 30} 個檔省略")

    if apply:
        for f, _, _ in delete_list:
            f.unlink()

    print(
        f"social/media 目前總大小：{total_after_mb:.2f} MB"
        f"（清理前 {total_before_mb:.2f} MB；GitHub Pages 整站上限 1024 MB）"
    )

    if apply:
        summary = (
            f"- 刪除 `{len(delete_list)}` 個檔，釋出 `{freed_mb:.2f} MB`\n"
            f"- `social/media` 目前總大小：`{total_after_mb:.2f} MB`（GitHub Pages 整站上限 1024 MB）\n"
            f"- 未被任何佇列引用的檔案（未刪）：`{len(orphan_list)}` 個"
        )
        report_path = write_status_report(
            status_path=args.status_file,
            source="cleanup.py --apply",
            scheduled=None,
            cleanup_summary=summary,
            root=ROOT,
            ig_queue=args.ig_queue,
            threads_queue=args.threads_queue,
            inbox_dir=args.inbox,
        )
        print(f"已更新狀態報告：{report_path}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
