"""Say whether the PM has recorded a go, so the site may be published (decision D26).

Prints go=true or go=false for $GITHUB_OUTPUT, and the reason on stderr. The answer
is no if the file is missing, invalid or says false. That is not an error: the checks
have still run, and only publishing is skipped.

    {"go": true, "date": "2026-12-31", "decision": "D30"}
"""

import json
import re
import sys
from datetime import date
from pathlib import Path

RELEASE = Path("documentation/pm-decisions/release.json")


def check(path):
    """Returns (go, reason)."""
    try:
        release = json.loads(path.read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        return False, "there is no release file"
    except (OSError, ValueError):
        return False, "the release file cannot be read as JSON"
    if not isinstance(release, dict) or release.get("go") is not True:
        return False, 'the release file does not say "go": true'
    try:
        date.fromisoformat(release.get("date"))
    except (TypeError, ValueError):
        return False, "the release file has no valid date"
    if not re.fullmatch(r"D?[1-9]\d*", str(release.get("decision")), re.ASCII):
        return False, "the release file has no decision number"
    return True, "the PM has recorded a go"


if __name__ == "__main__":
    go, reason = check(Path(sys.argv[1]) if len(sys.argv) > 1 else RELEASE)
    print(f"go={str(go).lower()}")
    print(f"Publish: {'yes' if go else 'no'}, because {reason}.", file=sys.stderr)
