"""Run with: python -m unittest discover -s scripts/tests"""

import json
import os
import sys
import tempfile
import threading
import unittest
import urllib.error
from contextlib import redirect_stderr, redirect_stdout
from datetime import date, datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from io import StringIO
from pathlib import Path
from unittest.mock import patch
from urllib.parse import parse_qs, urlparse

sys.path.insert(0, str(Path(__file__).parents[1]))
import daily_update as daily  # noqa: E402

REPO = "someone/some-repo"
DAY = date(2026, 12, 25)
NO_ISSUES = {"opened": [], "closed": [], "bugs": [], "next": []}
EMPTY = {"commits": [], "issues": NO_ISSUES, "decisions": [], "runs": []}
RELEASE_1 = {"number": 1, "state": "open"}
LATER = {"number": 2, "state": "open"}
DECISIONS = """# PM decisions

## D1. One page
- **Date:** 2026-12-24
- **Decision:** One page.

## D2. A `go` file
- **Status:** New
- **Date:** 2026-12-25
- **Decision:** Use a file.

## Owner feedback
2026-12-25. Not a decision.
"""
SITE = "- **Live site:** up. Checked at 9:00 PM on 2026-12-25."


def utc(*parts):
    return datetime(*parts, tzinfo=timezone.utc)


def commit(sha, when, message="Fix the thing", author="Sakshi", parents=1):
    person = {"name": author, "date": when}
    return {"sha": sha * 40, "parents": [{}] * parents,
            "commit": {"message": message, "author": person, "committer": person}}


def issue(number, title, created, closed=None, labels=(), milestone=None, **extra):
    return {"number": number, "title": title, "created_at": created, "closed_at": closed,
            "labels": [{"name": name} for name in labels], "milestone": milestone, **extra}


def run(run_id, created, conclusion, path=".github/workflows/publish.yml", name="Check and publish"):
    status = "completed" if conclusion else "in_progress"
    return {"id": run_id, "name": name, "status": status, "conclusion": conclusion, "created_at": created, "path": path}


class Dates(unittest.TestCase):
    def test_ordinary_days_use_the_right_offset(self):
        self.assertEqual(daily.day_bounds(date(2026, 12, 25)), (utc(2026, 12, 25, 5), utc(2026, 12, 26, 5)))
        self.assertEqual(daily.day_bounds(date(2026, 7, 1)), (utc(2026, 7, 1, 4), utc(2026, 7, 2, 4)))

    def test_clocks_forward_gives_a_23_hour_day(self):
        start, end = daily.day_bounds(date(2027, 3, 14))
        self.assertEqual((start, end), (utc(2027, 3, 14, 5), utc(2027, 3, 15, 4)))
        self.assertEqual(end - start, timedelta(hours=23))

    def test_clocks_back_gives_a_25_hour_day(self):
        start, end = daily.day_bounds(date(2027, 11, 7))
        self.assertEqual((start, end), (utc(2027, 11, 7, 4), utc(2027, 11, 8, 5)))
        self.assertEqual(end - start, timedelta(hours=25))

    def test_9_pm_is_the_same_day_in_both_seasons(self):
        self.assertEqual(daily.target_day(utc(2027, 3, 15, 1), True), date(2027, 3, 14))
        self.assertEqual(daily.target_day(utc(2027, 11, 8, 2), True), date(2027, 11, 7))

    def test_a_late_scheduled_run_still_means_yesterday(self):
        late = utc(2026, 12, 26, 6, 30)  # 1:30 AM in New York
        self.assertEqual(daily.target_day(late, True), date(2026, 12, 25))
        self.assertEqual(daily.target_day(late, False), date(2026, 12, 26))


class UntrustedText(unittest.TestCase):
    def test_text_cannot_leave_the_code_span(self):
        self.assertEqual(daily.as_code("plain"), "`plain`")
        self.assertEqual(daily.as_code("a `b` ``c"), "```a `b` ``c```")
        self.assertEqual(daily.as_code("`x`"), "`` `x` ``")

    def test_text_stays_on_one_line(self):
        self.assertEqual(daily.as_code("a\n<!-- daily-update:end -->\r\n# b\u2028c"),
                         "`a <!-- daily-update:end --> # b c`")

    def test_invisible_characters_are_dropped(self):
        self.assertEqual(daily.as_code("a\u202eb\u200bc\x1b[0m"), "`abc[0m`")
        self.assertEqual(daily.as_code("\u200b"), "(no title)")

    def test_long_text_is_cut(self):
        self.assertEqual(len(daily.as_code("x" * 500)), 122)


class Entry(unittest.TestCase):
    def test_a_day_without_work_says_so(self):
        text = daily.render(DAY, EMPTY, SITE, utc(2026, 12, 26, 2), REPO)
        self.assertIn("No work was recorded: no commits, and no issues opened or closed.", text)
        self.assertIn("up to 9:00 PM", text)
        self.assertEqual(text.count("None recorded."), 3)  # decisions, open bugs, next

    def test_a_part_that_could_not_be_read_says_so(self):
        facts = {"commits": None, "issues": None, "decisions": None, "runs": None}
        text = daily.render(DAY, facts, SITE, utc(2026, 12, 26, 2), REPO)
        self.assertEqual(text.count(daily.UNREADABLE), 7)
        self.assertNotIn("No work", text)
        self.assertNotIn("None recorded", text)

    def test_workflow_runs_alone_are_not_work(self):
        facts = {**EMPTY, "runs": [run(1, "", "success"), run(2, "", "failure"), run(3, "", None)]}
        text = daily.render(DAY, facts, SITE, utc(2026, 12, 26, 2), REPO)
        self.assertIn("No work was recorded", text)
        self.assertIn("1 failure, 1 not finished, 1 success", text)
        self.assertIn("(https://github.com/someone/some-repo/actions/runs/2)", text)

    def test_every_commit_is_listed(self):
        commits = [{"sha": f"{n:040x}", "subject": "x", "day": DAY} for n in range(35)]
        text = daily.render(DAY, {**EMPTY, "commits": commits}, SITE, utc(2026, 12, 27), REPO)
        self.assertIn("**Work done: 35 commits**", text)
        self.assertEqual(text.count("/commit/"), 35)
        self.assertIn("Covers the whole day", text)


class IssueFacts(unittest.TestCase):
    def facts(self, *issues):
        return daily.issue_facts(list(issues), DAY)

    def numbers(self, items):
        return [item["number"] for item in items]

    def test_open_bugs_of_any_age_worst_first(self):
        facts = self.facts(
            issue(1, "Minor", "2026-11-01T12:00:00Z", labels=["bug", "S3"]),
            issue(2, "Major", "2026-12-20T12:00:00Z", labels=["bug", "S2"]),
            issue(3, "Unrated", "2026-12-20T12:00:00Z", labels=["bug"]),
            issue(4, "Fixed", "2026-12-20T12:00:00Z", "2026-12-25T12:00:00Z", labels=["bug", "S1"]),
            issue(5, "Fixed the day after", "2026-12-20T12:00:00Z", "2026-12-26T12:00:00Z", labels=["bug", "S1"]),
            issue(6, "Found the day after", "2026-12-26T12:00:00Z", labels=["bug", "S1"]),
        )
        self.assertEqual(self.numbers(facts["bugs"]), [5, 2, 1, 3])
        text = daily.render(DAY, {**EMPTY, "issues": facts}, SITE, utc(2026, 12, 27), REPO)
        self.assertIn("`Major` (S2)", text)
        self.assertIn("`Unrated` (no severity)", text)

    def test_next_comes_from_the_earliest_open_milestone(self):
        old = "2026-12-20T12:00:00Z"
        facts = self.facts(
            issue(1, "Later", old, milestone=LATER),
            issue(2, "In a closed milestone", old, milestone={"number": 0, "state": "closed"}),
            issue(3, "A bug", old, labels=["bug"], milestone=RELEASE_1),
            issue(4, "No milestone", old),
            *[issue(n, f"Step {n}", old, labels=["owner", "blocked"] if n == 10 else [], milestone=RELEASE_1)
              for n in range(10, 17)],
        )
        self.assertEqual(self.numbers(facts["next"]), list(range(10, 17)))
        text = daily.render(DAY, {**EMPTY, "issues": facts}, SITE, utc(2026, 12, 27), REPO)
        self.assertIn("`Step 10` (owner, blocked)", text)
        self.assertIn("`Step 14`\n- and 2 more\n", text)
        self.assertNotIn("Step 15", text)


class DecisionLog(unittest.TestCase):
    def test_the_real_log_can_be_read(self):
        decisions = daily.read_decisions(Path(__file__).parents[2] / daily.DECISIONS)
        self.assertIn(("2026-12-24", "D27", "What each daily entry contains (BUG-10 and audit observation 6)"), decisions)


class HumanNotes(unittest.TestCase):
    def test_new_file_and_rerun(self):
        first = daily.merge(None, DAY, "one\n")
        again = daily.merge(first, DAY, "two\n")
        self.assertEqual(daily.merge(first, DAY, "one\n"), first)
        self.assertEqual(again.count("daily-update:start"), 1)
        self.assertNotIn("one", again)

    def test_a_file_written_by_hand_is_kept_whole(self):
        note = "# Daily update, 2026-12-24\n\nMy own words.\n"
        text = daily.merge(note, DAY, "facts\n")
        self.assertTrue(text.startswith(note.rstrip()))
        self.assertEqual(daily.merge(text, DAY, "facts\n"), text)

    def test_notes_around_the_block_are_kept(self):
        text = daily.merge(None, DAY, "one\n").replace("# Daily", "Before\n\n# Daily") + "\nAfter\n"
        new = daily.merge(text, DAY, "two\n")
        self.assertTrue(new.startswith("Before\n") and new.endswith("\nAfter\n"))
        self.assertIn("two", new)

    def test_an_edit_inside_the_block_is_kept(self):
        edited = daily.merge(None, DAY, "one\n").replace("one\n", "one\nA note by hand\n")
        new = daily.merge(edited, DAY, "two\n")
        self.assertIn(daily.KEPT_HEADING, new)
        self.assertIn("A note by hand", new)
        again = daily.merge(new, DAY, "three\n")
        self.assertEqual(again.count("A note by hand"), 1)

    def test_windows_line_endings_are_not_an_edit(self):
        text = daily.merge(None, DAY, "one\nmore\n").replace("\n", "\r\n")
        self.assertNotIn(daily.KEPT_HEADING, daily.merge(text, DAY, "two\n"))

    def test_damaged_markers_change_nothing(self):
        text = daily.merge(None, DAY, "one\n")
        for broken in (text.replace(daily.END, ""), text + text, text.replace("start ", "start x")):
            with self.assertRaises(ValueError):
                daily.merge(broken, DAY, "two\n")


class FakeGitHub(BaseHTTPRequestHandler):
    """Answers like the API and the live site. Tests change these class attributes."""
    data, fail, home, queries = {}, None, b"", []

    def do_GET(self):
        url = urlparse(self.path)
        self.queries.append((url.path, parse_qs(url.query), self.headers.get("Authorization")))
        name = url.path.removeprefix(f"/repos/{REPO}")
        if url.path == "/site/":
            status, body = (200, self.home) if self.home else (503, b"")
        elif name == self.fail or name not in self.data:
            status, body = 403, b"{}"
        else:
            data = self.data[name]
            if isinstance(data, list):
                page = int(parse_qs(url.query)["page"][0])
                data = data[(page - 1) * 100: page * 100]
                if name == "/actions/runs":
                    data = {"workflow_runs": data}
            status, body = 200, json.dumps(data).encode()
        self.send_response(status)
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *_):
        pass


class WholeRun(unittest.TestCase):
    """The real script, over HTTP, against sample data."""

    def setUp(self):
        FakeGitHub.data = {
            "": {"created_at": "2026-12-24T22:00:00Z"},
            "/commits": [
                commit("a", "2026-12-26T01:00:00Z", "Newest <b>bold</b>\n\nbody"),
                commit("b", "2026-12-25T05:00:00Z", "First of the day"),
                commit("c", "2026-12-25T04:59:59Z", "Late on the 24th"),
                commit("d", "2026-12-25T15:00:00Z", "Merge", parents=2),
                commit("e", "2026-12-25T15:00:00Z", "Daily update: 2026-12-24", author=daily.BOT_NAME),
                commit("f", "2026-12-25T16:00:00Z", "Daily update: my notes", author="Sakshi"),
            ],
            "/issues": [
                issue(1, "[x](javascript:alert(1)) @someone `code`", "2026-12-25T12:00:00Z"),
                issue(2, "Old", "2026-12-24T23:00:00Z", "2026-12-25T13:00:00Z"),
                issue(3, "A pull request", "2026-12-25T12:00:00Z", pull_request={}),
            ],
            "/actions/runs": [
                run(7, "2026-12-25T12:00:00Z", "success"),
                run(8, "2026-12-25T12:00:00Z", "failure", daily.WORKFLOW_PATH, "Daily update"),
            ],
        }
        FakeGitHub.fail, FakeGitHub.home, FakeGitHub.queries = None, daily.SITE_MARK.encode(), []
        self.server = HTTPServer(("127.0.0.1", 0), FakeGitHub)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.address = f"http://127.0.0.1:{self.server.server_port}"
        self.temporary = tempfile.TemporaryDirectory()
        self.folder = Path(self.temporary.name) / "daily-updates"
        self.folder.mkdir()
        self.decisions = Path(self.temporary.name) / "DECISIONS.md"
        self.decisions.write_text(DECISIONS, encoding="utf-8")

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.temporary.cleanup()

    def run_script(self, now="2026-12-26T02:00:00Z", event="schedule"):
        settings = {"GITHUB_REPOSITORY": REPO, "GITHUB_TOKEN": "sample", "GITHUB_API_URL": self.address,
                    "GITHUB_EVENT_NAME": event, "SITE_URL": f"{self.address}/site/"}
        quiet = StringIO()
        with patch.dict(os.environ, settings), redirect_stdout(quiet), redirect_stderr(quiet):
            daily.main(["--folder", str(self.folder), "--decisions", str(self.decisions), "--now", now])

    def read(self, day):
        return (self.folder / f"{day}.md").read_text(encoding="utf-8")

    def test_only_that_days_facts_are_written(self):
        self.run_script()
        text = self.read("2026-12-25")
        self.assertIn("**Work done: 4 commits**", text)
        self.assertLess(text.index("First of the day"), text.index("`Newest <b>bold</b>`"))
        self.assertIn("Daily update: my notes", text)
        self.assertIn("`Merge`", text)
        for absent in ("Late on the 24th", "Daily update: 2026-12-24", "A pull request", "runs/8"):
            self.assertNotIn(absent, text)
        self.assertEqual(text.count("/issues/1)"), 1)
        self.assertEqual(text.count("/issues/2)"), 1)
        self.assertIn("[D2](../pm-decisions/DECISIONS.md) ``A `go` file``", text)
        self.assertNotIn("One page", text)
        self.assertIn("`` [x](javascript:alert(1)) @someone `code` ``", text)
        self.assertIn("- `Check and publish`: 1 success", text)
        self.assertIn("up. Checked at 9:00 PM on 2026-12-25", text)

    def test_the_day_before_is_completed(self):
        self.run_script()
        text = self.read("2026-12-24")
        self.assertIn("Late on the 24th", text)
        self.assertIn("Covers the whole day", text)
        self.assertIn("not checked on this day", text)
        self.assertFalse((self.folder / "2026-12-23.md").exists())

    def test_the_recorded_site_status_survives_the_next_day(self):
        self.run_script()
        FakeGitHub.home = b""
        self.run_script("2026-12-27T02:00:00Z")
        self.assertIn("up. Checked at 9:00 PM on 2026-12-25", self.read("2026-12-25"))
        self.assertIn("not available, HTTP 503", self.read("2026-12-26"))
        self.assertIn("No work was recorded", self.read("2026-12-26"))

    def test_a_rerun_updates_and_does_not_repeat(self):
        self.run_script()
        first = self.read("2026-12-25")
        self.run_script()
        self.assertEqual(self.read("2026-12-25"), first)
        self.run_script("2026-12-26T03:00:00Z", "workflow_dispatch")
        self.assertEqual(self.read("2026-12-25").count("daily-update:start"), 1)
        self.assertIn("10:00 PM", self.read("2026-12-25"))

    def test_a_failed_part_is_named_and_the_rest_is_written(self):
        FakeGitHub.fail = "/actions/runs"
        self.run_script()
        text = self.read("2026-12-25")
        self.assertIn(f"**Checks**\n\n{daily.UNREADABLE}", text)
        self.assertIn("First of the day", text)

    def test_a_failed_part_never_replaces_recorded_facts(self):
        self.run_script()
        first = self.read("2026-12-25")
        FakeGitHub.fail = "/commits"
        self.run_script("2026-12-26T03:00:00Z", "workflow_dispatch")
        self.assertEqual(self.read("2026-12-25"), first)

    def test_nothing_is_written_when_github_does_not_answer(self):
        FakeGitHub.fail = ""
        with self.assertRaises(urllib.error.HTTPError):
            self.run_script()
        self.assertEqual(list(self.folder.iterdir()), [])

    def entries_with(self, subject):
        return [path.stem for path in sorted(self.folder.iterdir()) if subject in path.read_text(encoding="utf-8")]

    def test_a_late_push_is_listed_once_on_the_day_it_is_found(self):
        self.run_script()
        self.run_script("2026-12-27T02:00:00Z")
        FakeGitHub.data["/commits"].insert(1, commit("9", "2026-12-24T23:30:00Z", "Pushed late"))
        self.run_script("2026-12-28T02:00:00Z")
        self.assertEqual(self.entries_with("Pushed late"), ["2026-12-27"])
        self.assertIn("`Pushed late`, from 2026-12-24", self.read("2026-12-27"))
        for now in ("2026-12-28T03:00:00Z", "2026-12-29T02:00:00Z", "2026-12-30T02:00:00Z"):
            self.run_script(now)
            self.assertEqual(self.entries_with("Pushed late"), ["2026-12-27"])

    def test_commits_older_than_the_repository_are_listed_on_the_first_day(self):
        FakeGitHub.data[""] = {"created_at": "2026-12-25T15:00:00Z"}
        self.run_script()
        self.assertEqual(self.entries_with("Late on the 24th"), ["2026-12-25"])

    def test_every_commit_is_in_exactly_one_entry(self):
        for now in ("2026-12-26T02:00:00Z", "2026-12-26T02:30:00Z", "2026-12-27T02:00:00Z", "2026-12-28T02:00:00Z"):
            self.run_script(now)
        everything = "".join(path.read_text(encoding="utf-8") for path in self.folder.iterdir())
        for sha in "abcdf":
            self.assertEqual(everything.count(f"/commit/{sha * 40}"), 1, sha)
        self.assertNotIn("e" * 40, everything)

    def test_more_than_one_page_is_read(self):
        FakeGitHub.data["/commits"] = [
            {**commit("a", "2026-12-25T15:00:00Z"), "sha": f"{n:040x}"} for n in range(130)]
        self.run_script()
        self.assertIn("**Work done: 130 commits**", self.read("2026-12-25"))

    def test_the_request_covers_the_new_york_day(self):
        self.run_script()
        query = next(q for path, q, _ in FakeGitHub.queries if path.endswith("/runs"))
        self.assertIn(query["created"][0], ("2026-12-24T05:00:00Z..2026-12-25T05:00:00Z",
                                            "2026-12-25T05:00:00Z..2026-12-26T05:00:00Z"))
        self.assertEqual({a for path, _, a in FakeGitHub.queries if path != "/site/"}, {"Bearer sample"})
        self.assertEqual({a for path, _, a in FakeGitHub.queries if path == "/site/"}, {None})


class SiteMark(unittest.TestCase):
    def test_the_home_page_has_the_text_the_live_check_looks_for(self):
        home = Path(__file__).resolve().parents[2] / "docs" / "index.html"
        self.assertIn(daily.SITE_MARK, home.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
