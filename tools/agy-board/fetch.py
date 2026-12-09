#!/usr/bin/env python3
"""從 GitHub REST API 抓取 Antigravity 相關 PR，產出 agy-board/data.json。

只抓 head 分支以 agy/ 或 antigravity/ 開頭的 PR。
只在 items 內容有變動時才覆寫 agy-board/data.json，避免無意義 commit。
"""

import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_PATH = os.path.join(ROOT, "agy-board", "data.json")
DEFAULT_REPO = "jay0916746661/jimframe-site"
BRANCH_RE = re.compile(r"^(agy|antigravity)/", re.IGNORECASE)
TASK_RE = re.compile(r"\b(T\d{3,})\b", re.IGNORECASE)
OUTPUT_HEADING_RE = re.compile(r"^#{2,3}\s*產出\s*$")
NEXT_HEADING_RE = re.compile(r"^#{1,3}\s+\S")


def api_get(url: str, token: str | None) -> dict | list:
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "jimframe-site-agy-board",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def extract_task_id(branch: str, title: str, number: int) -> str:
    for text in (branch, title):
        m = TASK_RE.search(text or "")
        if m:
            return m.group(1).upper()
    return f"#{number}"


def resolve_status(pr: dict) -> str:
    if pr.get("merged_at"):
        return "已合併"
    if pr.get("state") == "closed":
        return "關閉"
    if pr.get("draft"):
        return "做中"
    return "等合併"


def parse_output_section(body: str | None) -> dict:
    result = {"duration": "", "summary": "", "link": ""}
    if not body:
        return result

    lines = body.replace("\r\n", "\n").split("\n")
    in_section = False
    section_lines: list[str] = []
    for line in lines:
        stripped = line.strip()
        if not in_section:
            if OUTPUT_HEADING_RE.match(stripped):
                in_section = True
            continue
        if NEXT_HEADING_RE.match(stripped):
            break
        section_lines.append(stripped)

    key_map = {
        "花多久": "duration",
        "交了什麼": "summary",
        "產出連結": "link",
    }
    line_re = re.compile(r"^(?:[-*•]\s*)?(?:\*\*)?(花多久|交了什麼|產出連結)(?:\*\*)?\s*[：:]\s*(.*)$")
    for line in section_lines:
        m = line_re.match(line)
        if not m:
            continue
        key = key_map[m.group(1)]
        val = m.group(2).strip()
        if len(val) >= 2 and val.startswith("`") and val.endswith("`"):
            val = val[1:-1].strip()
        result[key] = val

    return result


def fetch_matching_prs(repo: str, token: str | None) -> list[dict]:
    matched: list[dict] = []
    page = 1
    while True:
        url = f"https://api.github.com/repos/{repo}/pulls?state=all&per_page=100&page={page}"
        batch = api_get(url, token)
        if not isinstance(batch, list) or not batch:
            break
        for pr in batch:
            branch = (pr.get("head") or {}).get("ref") or ""
            if BRANCH_RE.match(branch):
                matched.append(pr)
        if len(batch) < 100:
            break
        page += 1

    items: list[dict] = []
    for pr in matched:
        number = int(pr["number"])
        detail = api_get(f"https://api.github.com/repos/{repo}/pulls/{number}", token)
        branch = (detail.get("head") or {}).get("ref") or ""
        title = (detail.get("title") or "").strip()
        items.append(
            {
                "number": number,
                "task_id": extract_task_id(branch, title, number),
                "title": title,
                "branch": branch,
                "status": resolve_status(detail),
                "url": detail.get("html_url") or "",
                "created_at": detail.get("created_at") or "",
                "merged_at": detail.get("merged_at"),
                "changed_files": int(detail.get("changed_files") or 0),
                "output": parse_output_section(detail.get("body")),
            }
        )

    items.sort(key=lambda x: x["number"], reverse=True)
    return items


def main() -> int:
    repo = os.environ.get("GITHUB_REPOSITORY") or DEFAULT_REPO
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or None

    try:
        items = fetch_matching_prs(repo, token)
    except urllib.error.HTTPError as exc:
        print(f"GitHub API 錯誤：HTTP {exc.code}", file=sys.stderr)
        return 1
    except urllib.error.URLError as exc:
        print(f"網路錯誤：{exc.reason}", file=sys.stderr)
        return 1

    old_items = None
    if os.path.exists(OUT_PATH):
        try:
            with open(OUT_PATH, encoding="utf-8") as f:
                old_data = json.load(f)
                old_items = old_data.get("items")
        except (OSError, json.JSONDecodeError):
            old_items = None

    if old_items == items:
        print(f"資料沒有變動（共 {len(items)} 筆），略過寫入。")
        return 0

    tz_taipei = dt.timezone(dt.timedelta(hours=8))
    payload = {
        "updated_at": dt.datetime.now(tz_taipei).replace(microsecond=0).isoformat(),
        "repo": repo,
        "items": items,
    }
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"已更新 {OUT_PATH}（共 {len(items)} 筆 PR）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
