"""Facts, labels, links, metadata and privacy. No browser needed.

The expected facts are written out here on purpose. If a number on the page
changes by accident, a test fails.
"""
import html
import json
import re
import struct
import urllib.request

import pytest

from conftest import ROOT

LABEL = "Sample case. The product, accounts, tickets and results are made up. No AI runs on this page."

APPROVED_LINKS = {
    "https://www.linkedin.com/in/sakshii-patiil",
    "https://github.com/sakshii-patiil",
    "https://github.com/sakshii-patiil/agentic-test-generator",
    "https://github.com/sakshii-patiil/subscription-e2e",
    "https://github.com/sakshii-patiil/ad-delivery-validator",
    "https://github.com/sakshii-patiil/data-pipeline-validator",
    "https://github.com/sakshii-patiil/sakshii-patiil.github.io/tree/main/documentation/qa-audits",
    "https://github.com/sakshii-patiil/sakshii-patiil.github.io/tree/main/documentation/pm-decisions",
    "https://claude.ai/artifact/4ZnY9o9cvf4oSpex2YfQHD",
}


@pytest.fixture(scope="module")
def source(site):
    return urllib.request.urlopen(site).read().decode("utf-8")


def text_of(markup):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", markup)).split())


@pytest.mark.parametrize("employer, title, dates, metrics", [
    ("State Street", "QA Automation Engineer", "July 2026 to present", ["31%", "42%"]),
    ("EdPlus at Arizona State University", "QA Automation Engineer", "November 2025 to May 2026",
     ["2 hours", "88%", "35%", "Zero critical P1 defects"]),
    ("Deloitte", "Software Verification Engineer", "September 2022 to July 2024", ["28%", "55%"]),
])
def test_each_role_has_its_own_dates_and_metrics(source, employer, title, dates, metrics):
    jobs = [text_of(job) for job in re.findall(r'<article class="job">.*?</article>', source, re.S)]
    [job] = [job for job in jobs if job.startswith(employer)]
    for fact in [title, dates, *metrics]:
        assert fact in job
    assert set(re.findall(r"\d+%", job)) == {m for m in metrics if m.endswith("%")}


def test_sample_label_is_on_the_preview_the_case_and_the_report(source):
    assert text_of(source).count(LABEL) == 3


def test_outbound_links_are_exactly_the_approved_ones(source):
    assert set(re.findall(r'<a [^>]*href="(https?:[^"]+)"', source)) == APPROVED_LINKS


def test_metadata(source, site):
    for wanted in [
        '<html lang="en">',
        '<link rel="canonical" href="https://sakshii-patiil.github.io/">',
        'property="og:image" content="https://sakshii-patiil.github.io/assets/social.png"',
        'property="og:image:alt"',
        'name="twitter:card" content="summary_large_image"',
    ]:
        assert wanted in source
    person = json.loads(re.search(r'application/ld\+json">(.*?)</script>', source, re.S)[1])
    assert (person["@type"], person["name"]) == ("Person", "Sakshi Patil")

    image = urllib.request.urlopen(site + "assets/social.png").read()
    assert struct.unpack(">II", image[16:24]) == (1200, 630)


def test_public_files_hold_no_private_details():
    """The whole repository is public, so this reads every text file in it."""
    private = {
        "phone number": r"\(?\b\d{3}\)?[ .-]\d{3}[ .-]\d{4}\b",
        "email address": r"[\w.+-]+@(?!example\.com)[\w-]+\.(?:com|edu|org|net|in)\b",
        "local file path": r"\b[A-Z]:[\\/]+(?:Users|Job)|/c/Users/|AppData[\\/]",
    }
    types = {".html", ".css", ".js", ".md", ".svg", ".txt", ".xml", ".py", ".ini", ".json", ".yml"}
    found = []
    for file in ROOT.rglob("*"):
        # This file holds the patterns themselves.
        if file.suffix not in types or ".git" in file.parts or file.name == "test_content.py":
            continue
        text = file.read_text(encoding="utf-8")
        found += [f"{name} in {file.relative_to(ROOT)}" for name, rule in private.items() if re.search(rule, text)]
    assert not found


def test_public_images_hold_no_text_metadata():
    found = []
    for file in ROOT.rglob("*.png"):
        data, position = file.read_bytes(), 8
        while position < len(data):
            size, kind = struct.unpack(">I4s", data[position:position + 8])
            if kind in (b"tEXt", b"zTXt", b"iTXt", b"eXIf"):
                found.append(f"{kind.decode()} in {file.relative_to(ROOT)}")
            position += size + 12
    assert not found
