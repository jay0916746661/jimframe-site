"""試驗片 72 小時自動對照單元測試（不打網路）。

涵蓋：
- 配對邏輯（手動對照表、-t／-exp-t 去掉後綴同帳號配對、配不到回傳 None 不亂猜）
- 72 小時門檻與資格篩選
- 1.5 倍判定規則（觀看或分享任一 >= 1.5 倍勝出，正片 0 分享不誤判）
- 同一對不重複比對、不重複開 Issue（含已關閉的 Issue）
- --dry-run 不寫檔、不開 Issue；無 token 清楚說明「沒有 token」並正常結束
- 輸出與 Issue 不含任何 token
- workflow 設定檢查
"""
import csv
import io
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import trial_compare as tc  # noqa: E402

TPE = timezone(timedelta(hours=8))
NOW = datetime(2026, 12, 12, 10, 15, tzinfo=TPE)
FAKE_USER_TOKEN = "EAAFAKEUSERTOKEN999999999"
FAKE_PAGE_TOKEN = "EAAFAKEPAGETOKEN888888888"
ROOT = Path(__file__).resolve().parents[2]
WORKFLOW_PATH = ROOT / ".github" / "workflows" / "trial-compare.yml"


def make_queue_row(rid, account, publish_at, post_id="", trial="", status="已發"):
    return {
        "id": rid,
        "account": account,
        "publish_at": publish_at,
        "type": "REEL",
        "media": "",
        "caption": "",
        "status": status,
        "post_id": post_id,
        "note": "",
        "retry": "",
        "trial": trial,
        "collab": "",
    }


class FakeGraph:
    def __init__(self, stats_by_post_id):
        self.stats = stats_by_post_id
        self.calls = []

    def get(self, path, token=None, **params):
        self.calls.append((path, params))
        if path == "me/accounts":
            return {
                "data": [
                    {
                        "id": "page_1",
                        "name": "Coffee Page",
                        "access_token": FAKE_PAGE_TOKEN,
                        "instagram_business_account": {
                            "id": "ig_1",
                            "username": "coffeestory101",
                        },
                    },
                    {
                        "id": "page_2",
                        "name": "Jazz Page",
                        "access_token": FAKE_PAGE_TOKEN,
                        "instagram_business_account": {
                            "id": "ig_2",
                            "username": "jazz101tw",
                        },
                    },
                    {
                        "id": "page_3",
                        "name": "Art Page",
                        "access_token": FAKE_PAGE_TOKEN,
                        "instagram_business_account": {
                            "id": "ig_3",
                            "username": "art101.tw",
                        },
                    },
                ]
            }
        if path.endswith("/insights"):
            mid = path.split("/")[0]
            rec = self.stats.get(mid, {})
            wanted = (params.get("metric") or "").split(",")
            data = []
            for m in wanted:
                if m in rec:
                    data.append({"name": m, "values": [{"value": rec[m]}]})
            return {"data": data}
        if path in self.stats:
            return {
                "id": path,
                "permalink": self.stats[path].get("permalink", f"https://www.instagram.com/reel/{path}/"),
            }
        raise RuntimeError(f"unexpected path {path} with token {FAKE_PAGE_TOKEN}")


class TrialCompareTest(unittest.TestCase):
    def test_pairing_matched_and_unmatched(self):
        """假資料：一組 -t 配得到（含 -r 與同名）、一組手動表配得到、一組配不到。"""
        queue = [
            make_queue_row("jazz-ep53-r", "jazz101tw", "2026-12-05 20:00", post_id="1001"),
            make_queue_row("jazz-ep53-t", "jazz101tw", "2026-12-05 20:20", post_id="1002", trial="SS_PERFORMANCE"),
            make_queue_row("coffee-guess-brew", "coffeestory101", "2026-12-03 20:00", post_id="1003"),
            make_queue_row("coffee-guess-brew-t", "coffeestory101", "2026-12-03 20:15", post_id="1004", trial="SS_PERFORMANCE"),
            make_queue_row("coffee-zk-z10-reel", "coffeestory101", "2026-12-09 12:30", post_id="1005"),
            make_queue_row("coffee-zk10-exp-t", "coffeestory101", "2026-12-09 12:45", post_id="1006", trial="SS_PERFORMANCE"),
            # 不同帳號有同名不應亂配
            make_queue_row("jazz-b01-r", "coffeestory101", "2026-12-01 20:00", post_id="1007"),
            make_queue_row("jazz-b01-t", "jazz101tw", "2026-12-01 20:15", post_id="1008", trial="SS_PERFORMANCE"),
        ]
        idx = tc.build_account_index(queue)
        manual = {"coffee-zk10-exp-t": "coffee-zk-z10-reel"}

        self.assertEqual(tc.match_official_row(queue[1], idx, manual)["id"], "jazz-ep53-r")
        self.assertEqual(tc.match_official_row(queue[3], idx, manual)["id"], "coffee-guess-brew")
        self.assertEqual(tc.match_official_row(queue[5], idx, manual)["id"], "coffee-zk-z10-reel")
        self.assertIsNone(tc.match_official_row(queue[7], idx, manual))

    def test_eligible_72h_filter(self):
        queue = [
            # 滿 72 小時 -> 入選
            make_queue_row("jazz-ep53-t", "jazz101tw", "2026-12-09 10:15", post_id="2001", trial="SS_PERFORMANCE"),
            # 未滿 72 小時 -> 跳過
            make_queue_row("jazz-ep54-t", "jazz101tw", "2026-12-09 10:16", post_id="2002", trial="SS_PERFORMANCE"),
            # 還沒發（無 post_id）-> 跳過
            make_queue_row("jazz-ep55-t", "jazz101tw", "2026-12-01 20:00", post_id="", trial="SS_PERFORMANCE", status="待發"),
            # 不是 SS_PERFORMANCE -> 跳過
            make_queue_row("jazz-ep56-t", "jazz101tw", "2026-12-01 20:00", post_id="2004", trial="MANUAL"),
            # 不是 -t / -exp-t -> 跳過
            make_queue_row("jazz-ep57-r", "jazz101tw", "2026-12-01 20:00", post_id="2005", trial="SS_PERFORMANCE"),
        ]
        eligible = tc.find_eligible_trials(queue, [], NOW)
        self.assertEqual([r["id"] for r in eligible], ["jazz-ep53-t"])

    def test_evaluate_pair_verdicts(self):
        self.assertEqual(tc.evaluate_pair(1000, 1500, 10, 5), ("1.50x", tc.VERDICT_WIN))
        self.assertEqual(tc.evaluate_pair(1000, 1200, 10, 20), ("2.00x", tc.VERDICT_WIN))
        self.assertEqual(tc.evaluate_pair(1000, 1490, 10, 14), ("1.49x", tc.VERDICT_KEEP))
        # 正片 0 分享、試驗 1 分享，觀看未達 1.5 倍 -> 不應因除以 0 誤判勝出
        self.assertEqual(tc.evaluate_pair(1000, 500, 0, 1), ("0.50x", tc.VERDICT_KEEP))

    def test_end_to_end_no_duplicate_compare_or_issue(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            queue_csv = tmp_dir / "ig_queue.csv"
            coffee_csv = tmp_dir / "trial_log_coffee.csv"
            art_csv = tmp_dir / "art_log.csv"
            results_csv = tmp_dir / "trial_results.csv"

            rows = [
                make_queue_row("jazz-ep53-r", "jazz101tw", "2026-12-05 20:00", post_id="3001"),
                make_queue_row("jazz-ep53-t", "jazz101tw", "2026-12-05 20:20", post_id="3002", trial="SS_PERFORMANCE"),
                make_queue_row("jazz-ep54-r", "jazz101tw", "2026-12-06 20:00", post_id="3003"),
                make_queue_row("jazz-ep54-t", "jazz101tw", "2026-12-06 20:20", post_id="3004", trial="SS_PERFORMANCE"),
                make_queue_row("jazz-orphan-t", "jazz101tw", "2026-12-06 20:20", post_id="3005", trial="SS_PERFORMANCE"),
            ]
            with open(queue_csv, "w", encoding="utf-8-sig", newline="") as f:
                w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
                w.writeheader()
                w.writerows(rows)

            graph = FakeGraph({
                "3001": {"views": 1000, "shares": 10, "permalink": "https://ig.test/3001"},
                "3002": {"views": 2000, "shares": 12, "permalink": "https://ig.test/3002"},
                "3003": {"views": 1000, "shares": 10, "permalink": "https://ig.test/3003"},
                "3004": {"views": 1100, "shares": 8, "permalink": "https://ig.test/3004"},
            })

            issues_store = []

            def fake_gh_api(method, path, token, data=None):
                if method == "GET" and "/issues?" in path:
                    return list(issues_store)
                if method == "POST" and path.endswith("/issues"):
                    item = {"number": len(issues_store) + 1, "title": data["title"], "body": data["body"]}
                    issues_store.append(item)
                    return item
                raise AssertionError(f"unexpected call {method} {path}")

            env = {"GITHUB_TOKEN": "ghp_fake_token_12345678", "GITHUB_REPOSITORY": "jay0916746661/jimframe-site"}
            with mock.patch.dict(os.environ, env, clear=False):
                code, new_rows = tc.run_compare(
                    graph,
                    FAKE_USER_TOKEN,
                    NOW,
                    queue_path=queue_csv,
                    coffee_log=coffee_csv,
                    art_log=art_csv,
                    results_path=results_csv,
                    dry_run=False,
                    api_call=fake_gh_api,
                )
                self.assertEqual(code, 0)
                self.assertEqual(len(new_rows), 3)
                self.assertEqual(len(issues_store), 1)
                self.assertEqual(issues_store[0]["title"], "試驗片勝出：jazz101tw jazz-ep53-t")
                self.assertIn("https://ig.test/3001", issues_store[0]["body"])
                self.assertIn("https://ig.test/3002", issues_store[0]["body"])
                self.assertNotIn(FAKE_USER_TOKEN, issues_store[0]["body"])
                self.assertNotIn(FAKE_PAGE_TOKEN, issues_store[0]["body"])

                csv_text = results_csv.read_text(encoding="utf-8-sig")
                self.assertNotIn(FAKE_USER_TOKEN, csv_text)
                self.assertNotIn(FAKE_PAGE_TOKEN, csv_text)
                saved = tc.load_existing_results(results_csv)
                verdicts = {r["試驗 id"]: r["判定"] for r in saved}
                self.assertEqual(verdicts["jazz-ep53-t"], tc.VERDICT_WIN)
                self.assertEqual(verdicts["jazz-ep54-t"], tc.VERDICT_KEEP)
                self.assertEqual(verdicts["jazz-orphan-t"], tc.VERDICT_UNMATCHED)

                # 第二次執行：同一對不會重複比對、不會重複開 Issue
                calls_before = len(graph.calls)
                code2, new_rows2 = tc.run_compare(
                    graph,
                    FAKE_USER_TOKEN,
                    NOW,
                    queue_path=queue_csv,
                    coffee_log=coffee_csv,
                    art_log=art_csv,
                    results_path=results_csv,
                    dry_run=False,
                    api_call=fake_gh_api,
                )
                self.assertEqual(code2, 0)
                self.assertEqual(new_rows2, [])
                self.assertEqual(len(graph.calls), calls_before)
                self.assertEqual(len(issues_store), 1)

                # 即使手動觸發 open_win_issue，同名 Issue 已存在也不會重複開
                opened = tc.open_win_issue(
                    new_rows[0], "https://ig.test/3001", "https://ig.test/3002", set(),
                    dry_run=False, api_call=fake_gh_api,
                )
                self.assertFalse(opened)
                self.assertEqual(len(issues_store), 1)

    def test_dry_run_no_write_and_no_issue(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            queue_csv = tmp_dir / "ig_queue.csv"
            results_csv = tmp_dir / "trial_results.csv"
            rows = [
                make_queue_row("jazz-ep53-r", "jazz101tw", "2026-12-05 20:00", post_id="4001"),
                make_queue_row("jazz-ep53-t", "jazz101tw", "2026-12-05 20:20", post_id="4002", trial="SS_PERFORMANCE"),
            ]
            with open(queue_csv, "w", encoding="utf-8-sig", newline="") as f:
                w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
                w.writeheader()
                w.writerows(rows)

            graph = FakeGraph({
                "4001": {"views": 100, "shares": 2},
                "4002": {"views": 300, "shares": 5},
            })
            called_issue = []

            def fail_if_called(*args, **kwargs):
                called_issue.append(args)
                raise AssertionError("dry-run 不應呼叫 GitHub API")

            code, new_rows = tc.run_compare(
                graph,
                FAKE_USER_TOKEN,
                NOW,
                queue_path=queue_csv,
                coffee_log=tmp_dir / "none1.csv",
                art_log=tmp_dir / "none2.csv",
                results_path=results_csv,
                dry_run=True,
                api_call=fail_if_called,
            )
            self.assertEqual(code, 0)
            self.assertEqual(len(new_rows), 1)
            self.assertFalse(results_csv.exists())
            self.assertEqual(called_issue, [])

    def test_no_token_dry_run_exits_cleanly(self):
        buf = io.StringIO()
        with mock.patch.object(tc.meta, "TOKEN", ""), mock.patch.dict(os.environ, {"META_USER_TOKEN": ""}, clear=False):
            with redirect_stdout(buf):
                code = tc.main(["--dry-run"])
        self.assertEqual(code, 0)
        self.assertIn("沒有 token", buf.getvalue())

    def test_workflow_file(self):
        text = WORKFLOW_PATH.read_text(encoding="utf-8")
        self.assertIn('cron: "15 2 * * *"', text)
        self.assertIn("workflow_dispatch:", text)
        self.assertIn("issues: write", text)
        self.assertIn("contents: write", text)
        self.assertIn("social/insights/trial_results.csv", text)
        self.assertIn("tools/meta-poster/trial_compare.py", text)


if __name__ == "__main__":
    unittest.main()
