"""Write documentation/daily-updates/YYYY-MM-DD.md from repository facts.

Facts come only from the GitHub API, the decision log and one request to the live
site. The script needs no AI service, no extra packages and no secret besides the
built-in token. Decision D27 says what an entry contains.

Each run writes two days, in New York time:
  - today, up to the moment of the run;
  - the day before, again, so work done after yesterday's run is not lost.

Every commit on main is listed in exactly one entry. If it reaches main too late for
its own day's entry, it is listed on the day it is found, with its date.

Only the block between the two marker comments belongs to this script. Everything
else in the file was written by a person and is left as it is. If someone edited
inside the block, their version is kept below the heading KEPT_HEADING.
"""

import argparse
import hashlib
import json
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

NEW_YORK = ZoneInfo("America/New_York")
FOLDER = Path("documentation/daily-updates")
DECISIONS = Path("documentation/pm-decisions/DECISIONS.md")
WORKFLOW_PATH = ".github/workflows/daily-update.yml"
COMMIT_PREFIX = "Daily update:"
BOT_NAME = "github-actions[bot]"
SITE_MARK = "<h1>Sakshi Patil</h1>"

START = "<!-- daily-update:start {digest} -->"
END = "<!-- daily-update:end -->"
BLOCK = re.compile(
    r"^<!-- daily-update:start (?P<digest>[0-9a-f]{16}) -->\r?\n"
    r"(?P<body>.*?)"
    r"^<!-- daily-update:end -->[ \t]*\r?$",
    re.MULTILINE | re.DOTALL,
)
ANY_MARKER = re.compile(r"^<!-- daily-update:(?:start|end)\b", re.MULTILINE)
SITE_LINE = re.compile(r"^- \*\*Live site:\*\* .*$", re.MULTILINE)
KEPT_HEADING = "## Kept from an edited automatic section"
COMMIT_LINK = re.compile(r"^- \[[0-9a-f]{7}\]\(\S+/commit/([0-9a-f]{40})\)", re.MULTILINE)
DECISION = re.compile(r"^## (?P<number>D\d+)\. (?P<title>.+?)\s*$(?P<body>.*?)(?=^## |\Z)", re.MULTILINE | re.DOTALL)
DECISION_DATE = re.compile(r"^- \*\*Date:\*\* (\d{4}-\d\d-\d\d)", re.MULTILINE)
SEVERITIES = ("S1", "S2", "S3", "S4")
MAX_NEXT = 5
UNREADABLE = "Could not be read during this run."
READ_ERRORS = (OSError, ValueError)  # OSError includes HTTP errors, lost connections and timeouts


# ---------- Dates ----------

def day_bounds(day):
    """Start and end of a New York day, in UTC. The day is 23 or 25 hours long when clocks change."""
    start = datetime(day.year, day.month, day.day, tzinfo=NEW_YORK)
    following = day + timedelta(days=1)
    end = datetime(following.year, following.month, following.day, tzinfo=NEW_YORK)
    return start.astimezone(timezone.utc), end.astimezone(timezone.utc)


def target_day(now, scheduled):
    """The day a run is about. The evening schedule can start late; before noon it still means yesterday."""
    local = now.astimezone(NEW_YORK)
    if scheduled and local.hour < 12:
        return local.date() - timedelta(days=1)
    return local.date()


def clock(moment):
    return moment.astimezone(NEW_YORK).strftime("%I:%M %p").lstrip("0")


def parse_time(text):
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def iso(moment):
    return moment.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ---------- Text ----------

def as_code(text, limit=120):
    """Show untrusted text, such as an issue title, as inline code.

    Nothing inside a code span is read as Markdown, HTML, a link or a mention.
    Control and invisible direction characters are dropped, and the fence is longer
    than any run of backticks in the text, so the text cannot close it.
    """
    spaced = "".join(" " if character.isspace() else character for character in str(text))
    visible = "".join(c for c in spaced if not unicodedata.category(c).startswith("C"))
    line = " ".join(visible.split())
    if not line:
        return "(no title)"
    if len(line) > limit:
        line = line[: limit - 3].rstrip() + "..."
    fence = "`" * (max((len(run) for run in re.findall("`+", line)), default=0) + 1)
    pad = " " if line.startswith("`") or line.endswith("`") else ""
    return f"{fence}{pad}{line}{pad}{fence}"


def count(number, noun):
    return f"{number} {noun}" if number == 1 else f"{number} {noun}s"


# ---------- GitHub ----------

class GitHub:
    def __init__(self, repository, token, api_url):
        if not re.fullmatch(r"[\w.-]+/[\w.-]+", repository):
            raise ValueError("GITHUB_REPOSITORY must look like owner/name")
        self.base = f"{api_url.rstrip('/')}/repos/{repository}"
        self.token = token

    def get(self, path="", **query):
        url = self.base + path + ("?" + urllib.parse.urlencode(query) if query else "")
        headers = {"Accept": "application/vnd.github+json", "User-Agent": "daily-update"}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        for attempt in range(3):
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as reply:
                    return json.load(reply)
            except urllib.error.HTTPError as error:
                if error.code < 500 or attempt == 2:
                    raise
            except (urllib.error.URLError, TimeoutError):
                if attempt == 2:
                    raise
            time.sleep(2 ** attempt)

    def pages(self, path, key=None, **query):
        page = 1
        while True:
            data = self.get(path, per_page=100, page=page, **query)
            items = data[key] if key else data
            yield from items
            if len(items) < 100:
                return
            page += 1


def is_own_commit(commit):
    """True for commits made by this workflow. A daily update written by a person still counts."""
    details = commit["commit"]
    return details["author"]["name"] == BOT_NAME and details["message"].startswith(COMMIT_PREFIX)


def read_commits(github):
    """Every commit on main except this workflow's own, oldest first."""
    commits = [
        {"sha": item["sha"], "subject": item["commit"]["message"].split("\n")[0],
         "day": parse_time(item["commit"]["committer"]["date"]).astimezone(NEW_YORK).date()}
        for item in github.pages("/commits") if not is_own_commit(item)
    ]
    return commits[::-1]


def read_issues(github):
    # The issues endpoint also returns pull requests, which have a "pull_request" key.
    issues = github.pages("/issues", state="all", sort="created", direction="asc")
    return [item for item in issues if "pull_request" not in item]


def read_runs(github, day):
    start, end = day_bounds(day)
    return [
        {"id": run["id"], "name": run["name"], "status": run["status"], "conclusion": run["conclusion"]}
        for run in github.pages("/actions/runs", key="workflow_runs", created=f"{iso(start)}..{iso(end)}")
        if start <= parse_time(run["created_at"]) < end and not run["path"].startswith(WORKFLOW_PATH)
    ]


def read_decisions(path):
    """(date, number, title) for each entry in the decision log."""
    text = path.read_text(encoding="utf-8")
    decisions = []
    for entry in DECISION.finditer(text):
        written = DECISION_DATE.search(entry["body"])
        if written:
            decisions.append((written[1], entry["number"], entry["title"]))
    if not decisions:
        raise ValueError(f"no dated decisions found in {path}")
    return decisions


def attempt(read, *arguments):
    """The result, or None if that part could not be read. The entry then says so."""
    try:
        return read(*arguments)
    except READ_ERRORS as error:
        print(f"{read.__name__} failed: {error}", file=sys.stderr)
        return None


# ---------- One day ----------

def labels(issue):
    return {label["name"] for label in issue["labels"]}


def issue_facts(issues, day):
    """Issues opened and closed on a day, then the open bugs and next steps as that day ended."""
    start, end = day_bounds(day)

    def inside(text):
        return bool(text) and start <= parse_time(text) < end

    still_open = [
        i for i in issues
        if parse_time(i["created_at"]) < end and not (i["closed_at"] and parse_time(i["closed_at"]) < end)
    ]
    planned = [i for i in still_open if i["milestone"] and i["milestone"]["state"] == "open"]
    earliest = min((i["milestone"]["number"] for i in planned), default=None)
    return {
        "opened": [i for i in issues if inside(i["created_at"])],
        "closed": [i for i in issues if inside(i["closed_at"])],
        "bugs": sorted((i for i in still_open if "bug" in labels(i)), key=lambda i: (severity(i), i["number"])),
        "next": [i for i in planned if i["milestone"]["number"] == earliest and "bug" not in labels(i)],
    }


def severity(issue):
    return next((name for name in SEVERITIES if name in labels(issue)), "no severity")


def listed_commits(folder):
    """Which day's entry already lists each commit."""
    listed = {}
    for path in sorted(folder.glob("????-??-??.md")):
        text = path.read_text(encoding="utf-8")
        blocks = list(BLOCK.finditer(text))
        for sha in COMMIT_LINK.findall(blocks[0]["body"] if len(blocks) == 1 else text):
            listed.setdefault(sha, date.fromisoformat(path.stem))
    return listed


def share_out(commits, days, listed):
    """Give each commit to one entry: where it is listed, else its own day, else today."""
    today = max(days)
    shares = {day: [] for day in days}
    for commit in commits:
        day = listed.get(commit["sha"])
        if day is None:
            day = commit["day"] if commit["day"] in days or commit["day"] > today else today
        if day in shares:
            shares[day].append(commit)
    return shares


# ---------- Live site ----------

def check_site(url, now):
    """One line about the live site. A site that is down is a fact to record, not an error."""
    when = f"{clock(now)} on {now.astimezone(NEW_YORK).date()}"
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "daily-update"})
        with urllib.request.urlopen(request, timeout=30) as reply:
            page = reply.read().decode("utf-8", "replace")
        state = "up" if SITE_MARK in page else "answered, but without the expected home page"
    except urllib.error.HTTPError as error:
        state = f"not available, HTTP {error.code}"
    except OSError:  # includes URLError and timeouts
        state = "could not be reached"
    return f"- **Live site:** {state}. Checked at {when}."


# ---------- The entry ----------

def render(day, facts, site_line, now, repository):
    """The text of the automatic section, without its markers. A part that is None could not be read."""
    web = f"https://github.com/{repository}"
    _, end = day_bounds(day)
    cover = "Covers the whole day" if now >= end else f"Covers the day up to {clock(now)}"
    lines = [f"_Written automatically from repository facts. {cover}, New York time._", ""]

    def section(title, items, show, empty="None recorded.", limit=None):
        lines.extend([f"**{title}**", ""])
        if items is None:
            lines.append(UNREADABLE)
        elif not items:
            lines.append(empty)
        else:
            lines.extend(show(item) for item in items[:limit])
            if limit and len(items) > limit:
                lines.append(f"- and {len(items) - limit} more")
        lines.append("")

    def show_issue(issue, note=""):
        number = int(issue["number"])
        return f"- [#{number}]({web}/issues/{number}) {as_code(issue['title'])}{note}"

    def show_commit(commit):
        late = "" if commit["day"] == day else f", from {commit['day']}"
        return f"- [{commit['sha'][:7]}]({web}/commit/{commit['sha']}) {as_code(commit['subject'])}{late}"

    def show_next(issue):
        waiting = [name for name in ("owner", "blocked") if name in labels(issue)]
        return show_issue(issue, f" ({', '.join(waiting)})" if waiting else "")

    commits, issues = facts["commits"], facts["issues"]
    opened, closed = (issues["opened"], issues["closed"]) if issues else (None, None)
    if commits == opened == closed == []:
        section("Work done", [], None, "No work was recorded: no commits, and no issues opened or closed.")
    else:
        section("Work done: commits" if commits is None else f"Work done: {count(len(commits), 'commit')}",
                commits, show_commit)
        section("Issues opened", opened, show_issue)
        section("Issues closed", closed, show_issue)

    section("Decisions", facts["decisions"], lambda d: f"- [{d[0]}](../pm-decisions/DECISIONS.md) {as_code(d[1])}")
    section("Open bugs", issues and issues["bugs"], lambda bug: show_issue(bug, f" ({severity(bug)})"))
    section("Next", issues and issues["next"], show_next, limit=MAX_NEXT)

    results = {}
    for run in facts["runs"] or []:
        results.setdefault(run["name"], []).append(run)

    def show_runs(item):
        name, runs = item
        outcomes = Counter(run["conclusion"] or "not finished" for run in runs)
        summary = ", ".join(f"{number} {outcome.replace('_', ' ')}" for outcome, number in sorted(outcomes.items()))
        failed = [int(run["id"]) for run in runs if run["conclusion"] in ("failure", "timed_out", "startup_failure")]
        links = " ".join(f"[run {run_id}]({web}/actions/runs/{run_id})" for run_id in failed)
        return f"- {as_code(name)}: {summary}" + (f". Failed: {links}" if failed else "")

    section("Checks", None if facts["runs"] is None else sorted(results.items()), show_runs,
            "- No workflow runs, not counting this daily update.")
    if lines[-2].startswith("- "):
        lines.pop()  # keep the list together
    lines.append(site_line)
    return "\n".join(lines) + "\n"


def digest(body):
    return hashlib.sha256(body.replace("\r\n", "\n").encode()).hexdigest()[:16]


def wrap(body):
    return f"{START.format(digest=digest(body))}\n{body}{END}"


def merge(existing, day, body):
    """Put the automatic section into a file, and keep every word a person wrote."""
    if existing is None or not existing.strip():
        return f"# Daily update, {day}\n\n{wrap(body)}\n"

    blocks = list(BLOCK.finditer(existing))
    markers = len(ANY_MARKER.findall(existing))
    if not markers:
        return f"{existing.rstrip()}\n\n## Repository facts\n\n{wrap(body)}\n"
    if len(blocks) != 1 or markers != 2:
        raise ValueError(f"{day}: the daily-update markers are damaged, so nothing was changed")

    block = blocks[0]
    before, after = existing[: block.start()], existing[block.end():]
    if digest(block["body"]) == block["digest"]:
        return before + wrap(body) + after
    kept = block["body"].strip()
    return f"{before}{wrap(body)}{after.rstrip()}\n\n{KEPT_HEADING}\n\n{kept}\n"


def update(folder, day, facts, now, repository, site_line):
    """Write one entry. site_line is None for a past day: keep what was recorded that day."""
    path = folder / f"{day}.md"
    existing = path.read_bytes().decode("utf-8") if path.exists() else None
    if None in facts.values() and ANY_MARKER.search(existing or ""):
        print(f"kept {path.as_posix()} as it was, because part of the facts could not be read")
        return
    if site_line is None:
        block = BLOCK.search(existing or "")
        recorded = SITE_LINE.search(block["body"]) if block else None
        site_line = recorded[0].rstrip("\r") if recorded else "- **Live site:** not checked on this day."
    text = merge(existing, day, render(day, facts, site_line, now, repository))
    if text != existing:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))
        print(f"wrote {path.as_posix()}")
    else:
        print(f"no change to {path.as_posix()}")


def main(arguments=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--folder", type=Path, default=FOLDER)
    parser.add_argument("--decisions", type=Path, default=DECISIONS)
    parser.add_argument("--now", type=parse_time, help="pretend it is this time (ISO 8601 with offset), for testing")
    options = parser.parse_args(arguments)

    repository = os.environ["GITHUB_REPOSITORY"]
    github = GitHub(repository, os.environ.get("GITHUB_TOKEN"),
                    os.environ.get("GITHUB_API_URL", "https://api.github.com"))
    now = options.now or datetime.now(timezone.utc)
    today = target_day(now, os.environ.get("GITHUB_EVENT_NAME") == "schedule")
    yesterday = today - timedelta(days=1)
    first_day = parse_time(github.get()["created_at"]).astimezone(NEW_YORK).date()

    # Collect everything before writing anything.
    days = [yesterday, today] if yesterday >= first_day else [today]
    commits = attempt(read_commits, github)
    issues = attempt(read_issues, github)
    decisions = attempt(read_decisions, options.decisions)
    shares = share_out(commits, days, listed_commits(options.folder)) if commits is not None else {}
    facts = {
        day: {
            "commits": shares.get(day),
            "issues": None if issues is None else issue_facts(issues, day),
            "decisions": None if decisions is None else [d[1:] for d in decisions if d[0] == str(day)],
            "runs": attempt(read_runs, github, day),
        }
        for day in days
    }
    site_line = check_site(os.environ["SITE_URL"], now)

    for day in sorted(facts):
        update(options.folder, day, facts[day], now, repository, site_line if day == today else None)


if __name__ == "__main__":
    try:
        main()
    except (urllib.error.URLError, TimeoutError, ValueError) as error:
        sys.exit(f"Daily update failed, nothing should be committed: {error}")
