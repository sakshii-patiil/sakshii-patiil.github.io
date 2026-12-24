"""Check that the live site is the version in docs/.

Every published file must come back unchanged, and a missing address must give the
404 page. GitHub Pages can take a few minutes to serve a new version, so the check
repeats until it passes or runs out of attempts.

Usage: python scripts/smoke_check.py https://example.github.io/
"""

import argparse
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


def fetch(url):
    """Status and body. A query that changes each time avoids an old cached copy."""
    request = urllib.request.Request(f"{url}?smoke={time.time_ns()}", headers={"User-Agent": "smoke-check"})
    try:
        with urllib.request.urlopen(request, timeout=20) as reply:
            return reply.status, reply.read()
    except urllib.error.HTTPError as error:
        return error.code, error.read()
    except OSError as error:
        return 0, str(error).encode()


def problems(site, folder):
    found = []
    files = sorted(path for path in folder.rglob("*") if path.is_file())
    for path in files:
        name = path.relative_to(folder).as_posix()
        if any(part.startswith(".") for part in name.split("/")):
            continue  # hidden files, such as .nojekyll, are not published
        status, body = fetch(site + urllib.parse.quote(name))
        if status != 200:
            found.append(f"{name}: HTTP {status}")
        elif body != path.read_bytes():
            found.append(f"{name}: differs from the version in {folder}")

    status, body = fetch(site)
    if status != 200 or body != (folder / "index.html").read_bytes():
        found.append(f"home page: HTTP {status}, or not the new version")
    status, body = fetch(site + "no/such/page")
    if status != 404 or body != (folder / "404.html").read_bytes():
        found.append(f"missing page: HTTP {status}, or not the site's 404 page")
    return found


def main(arguments=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("site")
    parser.add_argument("--folder", type=Path, default=Path("docs"))
    parser.add_argument("--attempts", type=int, default=10)
    parser.add_argument("--wait", type=float, default=20, help="seconds between attempts")
    options = parser.parse_args(arguments)

    for attempt in range(1, options.attempts + 1):
        found = problems(options.site.rstrip("/") + "/", options.folder)
        if not found:
            print(f"The live site matches {options.folder.as_posix()}.")
            return 0
        print(f"Attempt {attempt} of {options.attempts}:", *found, sep="\n  ", flush=True)
        if attempt < options.attempts:
            time.sleep(options.wait)
    return 1


if __name__ == "__main__":
    sys.exit(main())
