"""社群發文排程器：把 social/inbox/ 的成品排進 IG 與 Threads 佇列。

用法：
  python3 tools/scheduler/schedule.py            # 預設 --dry-run，只印出會排什麼，不改檔
  python3 tools/scheduler/schedule.py --apply    # 真的搬素材、寫入佇列、更新 social/status/latest.md
"""
import argparse
import csv
import json
import shutil
import subprocess
import sys
from collections import Counter
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta
from pathlib import Path

from common import (
    DEFAULT_IG_QUEUE,
    DEFAULT_INBOX,
    DEFAULT_MEDIA,
    DEFAULT_SLOTS,
    DEFAULT_STATUS,
    DEFAULT_THREADS_QUEUE,
    IG_FIELDS,
    PAGES_BASE,
    ROOT,
    THREADS_FIELDS,
    TPE,
    append_csv_rows,
    parse_dt,
    read_csv,
    write_status_report,
)

MAX_VIDEO_BYTES = 25 * 1024 * 1024  # 25 MB
MAX_IG_PER_MINUTE = 4               # IG 發文程式每次最多 4 則
THREADS_OFFSET = timedelta(minutes=30)
CAROUSEL_EXTS = {".jpg", ".jpeg", ".png"}
WEEKDAY_MAP = {
    "mon": 0, "tue": 1, "wed": 2, "thu": 3, "fri": 4, "sat": 5, "sun": 6,
}


@dataclass
class AccountSlotConfig:
    account: str
    media_dir: str
    weekdays: set
    slots: list  # list of (carousel_time | None, reel_time | None)


def parse_hhmm(s):
    s = (s or "").strip()
    if not s or s in ("—", "-"):
        return None
    h, m = s.split(":")
    return time(int(h), int(m))


def parse_weekdays(s):
    s = (s or "").strip().lower()
    if not s or s == "daily":
        return set(range(7))
    days = set()
    for part in s.split(","):
        p = part.strip()[:3]
        if p in WEEKDAY_MAP:
            days.add(WEEKDAY_MAP[p])
    if not days:
        raise ValueError(f"無法解析 days 設定：{s!r}")
    return days


def load_slots(path):
    configs = {}
    with Path(path).open("r", encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            acct = (r.get("account") or "").strip()
            if not acct:
                continue
            slots = []
            for idx in (1, 2):
                ct = parse_hhmm(r.get(f"slot{idx}_carousel"))
                rt = parse_hhmm(r.get(f"slot{idx}_reel"))
                if ct is not None or rt is not None:
                    slots.append((ct, rt))
            if not slots:
                continue
            configs[acct] = AccountSlotConfig(
                account=acct,
                media_dir=(r.get("media_dir") or acct).strip(),
                weekdays=parse_weekdays(r.get("days")),
                slots=slots,
            )
    return configs


def order_sort_key(post, ep_dir_name):
    raw = post.get("order")
    try:
        num = float(raw) if raw is not None and str(raw).strip() != "" else float("inf")
    except (ValueError, TypeError):
        num = float("inf")
    ep_id = (post.get("id") or ep_dir_name).strip()
    return (num, ep_id)


def find_next_slot(cfg, after_dt, min_date, used_slots, has_carousel, has_reel):
    """找下一個不早於 min_date、嚴格晚於 after_dt、且尚未被使用的 slot。"""
    start_date = min_date
    if after_dt is not None and after_dt.date() > start_date:
        start_date = after_dt.date()
    d = start_date
    for _ in range(3650):  # 最多往後找 10 年，避免無限迴圈
        if d.weekday() in cfg.weekdays:
            for slot_idx, (ct, rt) in enumerate(cfg.slots):
                if (d, slot_idx) in used_slots:
                    continue
                c_dt = datetime.combine(d, ct, tzinfo=TPE) if ct else None
                r_dt = datetime.combine(d, rt, tzinfo=TPE) if rt else None
                if has_carousel and c_dt is None:
                    c_dt = r_dt
                if has_reel and r_dt is None:
                    r_dt = c_dt
                active = [t for t in (c_dt if has_carousel else None, r_dt if has_reel else None) if t]
                if not active:
                    continue
                slot_start = min(active)
                slot_end = max(active)
                if after_dt is not None and slot_start <= after_dt:
                    continue
                return d, slot_idx, c_dt if has_carousel else None, r_dt if has_reel else None, slot_end
        d += timedelta(days=1)
    raise RuntimeError(f"找不到 {cfg.account} 的可用時段")


def resolve_ig_time(dt, ig_counts):
    """同一個時間點跨帳號超過 4 則 IG 時，每次往後挪 5 分鐘。"""
    while ig_counts[dt.strftime("%Y-%m-%d %H:%M")] >= MAX_IG_PER_MINUTE:
        dt += timedelta(minutes=5)
    ig_counts[dt.strftime("%Y-%m-%d %H:%M")] += 1
    return dt


def prefixed_name(ep_id, filename):
    if filename.startswith(f"{ep_id}_") or filename.startswith(f"{ep_id}-"):
        return filename
    return f"{ep_id}_{filename}"


def compress_video_crf22(src, dst):
    """超過 25MB 的影片依 social/media/README.md 規格以 -crf 22 重壓。"""
    cmd = [
        "ffmpeg", "-y", "-i", str(src),
        "-c:v", "libx264", "-preset", "slow", "-crf", "22",
        "-maxrate", "5M", "-bufsize", "10M",
        "-profile:v", "high", "-pix_fmt", "yuv420p",
        "-vf", "scale=1080:1920", "-r", "30",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-movflags", "+faststart",
        str(dst),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode != 0:
        raise RuntimeError(f"ffmpeg 壓縮失敗（exit {res.returncode}）：{res.stderr[-300:]}")


def build_parser():
    p = argparse.ArgumentParser(description="社群發文排程器（收件匣 → IG／Threads 佇列）")
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="只預覽排程結果，不動任何檔案（預設）")
    mode.add_argument("--apply", action="store_true", help="搬移素材、寫入兩個佇列並更新狀態報告")
    p.add_argument("--slots", type=Path, default=DEFAULT_SLOTS, help="時段設定 CSV 路徑")
    p.add_argument("--inbox", type=Path, default=DEFAULT_INBOX, help="收件匣資料夾路徑")
    p.add_argument("--media-dir", type=Path, default=DEFAULT_MEDIA, help="素材輸出根目錄（預設 social/media）")
    p.add_argument("--ig-queue", type=Path, default=DEFAULT_IG_QUEUE, help="IG 佇列 CSV 路徑")
    p.add_argument("--threads-queue", type=Path, default=DEFAULT_THREADS_QUEUE, help="Threads 佇列 CSV 路徑")
    p.add_argument("--status-file", type=Path, default=DEFAULT_STATUS, help="狀態報告輸出路徑")
    p.add_argument("--today", type=str, default="", help="測試用：覆寫今天日期（YYYY-MM-DD）")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    apply = args.apply
    today = date.fromisoformat(args.today) if args.today else datetime.now(TPE).date()
    tomorrow = today + timedelta(days=1)

    slot_configs = load_slots(args.slots)
    ig_fields, ig_rows = read_csv(args.ig_queue, IG_FIELDS)
    th_fields, th_rows = read_csv(args.threads_queue, THREADS_FIELDS)

    existing_ig_ids = {(r.get("id") or "").strip() for r in ig_rows if (r.get("id") or "").strip()}
    existing_th_ids = {(r.get("id") or "").strip() for r in th_rows if (r.get("id") or "").strip()}

    ig_counts = Counter()
    last_pending_ig = {}
    for r in ig_rows:
        if (r.get("status") or "").strip() != "待發":
            continue
        dt = parse_dt(r.get("publish_at"))
        if dt is None:
            continue
        ig_counts[dt.strftime("%Y-%m-%d %H:%M")] += 1
        acct = (r.get("account") or "").strip().lstrip("@")
        if acct not in last_pending_ig or dt > last_pending_ig[acct]:
            last_pending_ig[acct] = dt

    last_pending_th = {}
    for r in th_rows:
        if (r.get("status") or "").strip() != "待發":
            continue
        dt = parse_dt(r.get("publish_at"))
        if dt is None:
            continue
        acct = (r.get("account") or "").strip().lstrip("@")
        # Threads 是 IG + 30 分，推回等效 IG 時段作為無 IG 待發時的參考
        ref = dt - THREADS_OFFSET
        if acct not in last_pending_th or ref > last_pending_th[acct]:
            last_pending_th[acct] = ref

    inbox = Path(args.inbox)
    if not inbox.exists():
        print(f"收件匣不存在：{inbox}")
        return 0

    new_ig_rows = []
    new_th_rows = []
    scheduled_summary = []
    mode_tag = "執行" if apply else "預覽"

    for acct_dir in sorted(inbox.iterdir()):
        if not acct_dir.is_dir() or acct_dir.name.startswith("."):
            continue
        acct = acct_dir.name
        cfg = slot_configs.get(acct)
        if cfg is None:
            print(f"[警告] {acct} 不在 {args.slots} 裡，略過")
            continue

        episodes = []
        for ep_dir in sorted(acct_dir.iterdir()):
            if not ep_dir.is_dir() or ep_dir.name.startswith("."):
                continue
            post_file = ep_dir / "post.json"
            if not post_file.exists():
                print(f"[警告] {acct}/{ep_dir.name} 缺少 post.json，略過")
                continue
            try:
                post = json.loads(post_file.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError) as e:
                print(f"[警告] {acct}/{ep_dir.name}/post.json 讀取失敗（{e}），略過")
                continue
            episodes.append((ep_dir, post))

        episodes.sort(key=lambda item: order_sort_key(item[1], item[0].name))

        cursor_dt = last_pending_ig.get(acct) or last_pending_th.get(acct)
        used_slots = set()

        for ep_dir, post in episodes:
            ep_id = (post.get("id") or ep_dir.name).strip()
            carousel_files = sorted(
                p for p in ep_dir.iterdir()
                if p.is_file() and p.name.startswith("carousel_") and p.suffix.lower() in CAROUSEL_EXTS
            )
            reel_file = ep_dir / "reel.mp4"
            if not reel_file.is_file():
                reel_file = None

            has_carousel = len(carousel_files) > 0
            has_reel = reel_file is not None
            if not has_carousel and not has_reel:
                print(f"[警告] {acct}/{ep_id} 沒有 carousel_*.jpg 也沒有 reel.mp4，略過")
                continue

            ig_c_id = f"{ep_id}-c"
            ig_r_id = f"{ep_id}-r"
            th_c_id = f"{ep_id}-t"
            th_r_id = f"{ep_id}-tv"

            need_ig_c = has_carousel and ig_c_id not in existing_ig_ids
            need_ig_r = has_reel and ig_r_id not in existing_ig_ids
            need_th_c = has_carousel and th_c_id not in existing_th_ids
            need_th_r = has_reel and th_r_id not in existing_th_ids

            if not (need_ig_c or need_ig_r or need_th_c or need_th_r):
                print(f"[略過] {acct}/{ep_id}：所有 id 已存在於佇列，不重複寫")
                continue

            min_date = tomorrow
            nb = (post.get("not_before") or "").strip()
            if nb:
                try:
                    nb_date = date.fromisoformat(nb[:10])
                    if nb_date > min_date:
                        min_date = nb_date
                except ValueError:
                    print(f"[警告] {acct}/{ep_id} 的 not_before 格式無效（{nb!r}），改用明天起算")

            slot_date, slot_idx, c_dt, r_dt, slot_end = find_next_slot(
                cfg, cursor_dt, min_date, used_slots, has_carousel, has_reel
            )
            used_slots.add((slot_date, slot_idx))

            ig_c_dt = resolve_ig_time(c_dt, ig_counts) if need_ig_c else None
            ig_r_dt = resolve_ig_time(r_dt, ig_counts) if need_ig_r else None
            th_c_dt = (ig_c_dt or c_dt) + THREADS_OFFSET if need_th_c else None
            th_r_dt = (ig_r_dt or r_dt) + THREADS_OFFSET if need_th_r else None

            end_candidates = [t for t in (cursor_dt, slot_end, ig_c_dt, ig_r_dt) if t is not None]
            cursor_dt = max(end_candidates)

            carousel_rels = [
                f"social/media/{cfg.media_dir}/{prefixed_name(ep_id, p.name)}"
                for p in carousel_files
            ]
            reel_rel = f"social/media/{cfg.media_dir}/{prefixed_name(ep_id, reel_file.name)}" if reel_file else ""

            caption = post.get("caption") or ""
            threads_text = post.get("threads_text") or ""
            topic_tag = (post.get("topic_tag") or "").strip()
            if len(threads_text) > 500:
                print(f"[警告] {acct}/{ep_id} threads_text 超過 500 字（{len(threads_text)} 字）")

            ep_ig_rows = []
            ep_th_rows = []

            if need_ig_c:
                ep_ig_rows.append({
                    "id": ig_c_id,
                    "account": acct,
                    "publish_at": ig_c_dt.strftime("%Y-%m-%d %H:%M"),
                    "type": "carousel",
                    "media": " ".join(carousel_rels),
                    "caption": caption,
                    "status": "待發",
                    "post_id": "", "note": "", "retry": "", "trial": "", "collab": "",
                })
            if need_ig_r:
                ep_ig_rows.append({
                    "id": ig_r_id,
                    "account": acct,
                    "publish_at": ig_r_dt.strftime("%Y-%m-%d %H:%M"),
                    "type": "reel",
                    "media": reel_rel,
                    "caption": caption,
                    "status": "待發",
                    "post_id": "", "note": "", "retry": "", "trial": "", "collab": "",
                })
            if need_th_c:
                ep_th_rows.append({
                    "id": th_c_id,
                    "account": acct,
                    "publish_at": th_c_dt.strftime("%Y-%m-%d %H:%M"),
                    "text": threads_text,
                    "image_url": "|".join(PAGES_BASE + p for p in carousel_rels[:20]),
                    "topic_tag": topic_tag,
                    "status": "待發",
                    "post_id": "", "note": "", "retry": "", "thread_group": "", "thread_seq": "",
                })
            if need_th_r:
                ep_th_rows.append({
                    "id": th_r_id,
                    "account": acct,
                    "publish_at": th_r_dt.strftime("%Y-%m-%d %H:%M"),
                    "text": threads_text,
                    "image_url": PAGES_BASE + reel_rel,
                    "topic_tag": topic_tag,
                    "status": "待發",
                    "post_id": "", "note": "", "retry": "", "thread_group": "", "thread_seq": "",
                })

            needs_compress = reel_file is not None and reel_file.stat().st_size > MAX_VIDEO_BYTES
            print(f"[{mode_tag}] {acct} / {ep_id}（slot {slot_idx + 1}）")
            for row in ep_ig_rows:
                print(f"  IG      {row['id']}  {row['publish_at']}  {row['type']:8s}  {row['media']}")
            for row in ep_th_rows:
                print(f"  Threads {row['id']}  {row['publish_at']}  {row['image_url']}")
            if needs_compress:
                mb = reel_file.stat().st_size / (1024 * 1024)
                print(f"  影片 {mb:.1f} MB > 25 MB，{'將以 -crf 22 重壓' if not apply else '以 -crf 22 重壓中'}")

            if apply:
                dest_dir = Path(args.media_dir) / cfg.media_dir
                dest_dir.mkdir(parents=True, exist_ok=True)
                if reel_file is not None:
                    dest_reel = dest_dir / prefixed_name(ep_id, reel_file.name)
                    if needs_compress:
                        compress_video_crf22(reel_file, dest_reel)
                        reel_file.unlink()
                    else:
                        shutil.move(str(reel_file), str(dest_reel))
                for img in carousel_files:
                    dest_img = dest_dir / prefixed_name(ep_id, img.name)
                    shutil.move(str(img), str(dest_img))
                shutil.rmtree(ep_dir)

            for row in ep_ig_rows:
                existing_ig_ids.add(row["id"])
            for row in ep_th_rows:
                existing_th_ids.add(row["id"])
            new_ig_rows.extend(ep_ig_rows)
            new_th_rows.extend(ep_th_rows)
            scheduled_summary.append({
                "account": acct,
                "ep_id": ep_id,
                "ig_c": ig_c_dt.strftime("%Y-%m-%d %H:%M") if ig_c_dt else "",
                "ig_r": ig_r_dt.strftime("%Y-%m-%d %H:%M") if ig_r_dt else "",
                "th_c": th_c_dt.strftime("%Y-%m-%d %H:%M") if th_c_dt else "",
                "th_r": th_r_dt.strftime("%Y-%m-%d %H:%M") if th_r_dt else "",
            })

    print(
        f"\n完成（{'已套用' if apply else 'dry-run，未改任何檔'}）："
        f"{len(scheduled_summary)} 集、IG +{len(new_ig_rows)} 列、Threads +{len(new_th_rows)} 列"
    )

    if apply:
        append_csv_rows(args.ig_queue, ig_fields, new_ig_rows)
        append_csv_rows(args.threads_queue, th_fields, new_th_rows)
        report_path = write_status_report(
            status_path=args.status_file,
            source="schedule.py --apply",
            scheduled=scheduled_summary,
            cleanup_summary=None,
            root=ROOT,
            ig_queue=args.ig_queue,
            threads_queue=args.threads_queue,
            inbox_dir=args.inbox,
        )
        print(f"已更新狀態報告：{report_path}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
