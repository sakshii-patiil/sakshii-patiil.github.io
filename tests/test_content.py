"""Words, facts, labels, links, metadata and privacy.

The expected facts are written out here on purpose. If a number on a page
changes by accident, a test fails.
"""
import html
import json
import re
import struct
import urllib.error
import urllib.parse
import urllib.request

import pytest

from conftest import HOME, MISSING, ROOT, WORK

ADDRESS = "https://sakshii-patiil.github.io/"
LINKEDIN = "https://www.linkedin.com/in/sakshii-patiil"
GITHUB = "https://github.com/sakshii-patiil"
COPY = ROOT / "documentation" / "ux-designs" / "round-4-content.md"

LINKS = {
    HOME: {LINKEDIN, GITHUB, "https://claude.ai/artifact/4ZnY9o9cvf4oSpex2YfQHD"},
    WORK: {
        LINKEDIN,
        f"{GITHUB}/agentic-test-generator",
        f"{GITHUB}/subscription-e2e",
        f"{GITHUB}/ad-delivery-validator",
        f"{GITHUB}/data-pipeline-validator",
        f"{GITHUB}/sakshii-patiil.github.io/tree/main/documentation/qa-audits",
        f"{GITHUB}/sakshii-patiil.github.io/tree/main/documentation/pm-decisions",
    },
}

# Every number a visitor can read, as the brief states it. 88% is left out on purpose:
# the brief has it, but the exact starting time is not known.
NUMBERS = {
    HOME: {"3+", "31%", "35%", "55%", "42%", "28%", "40%", "25%", "35+", "6", "12", "40+", "5", "2",
           "2022", "2024", "2025", "2026"},
    WORK: {"2", "31%", "35%", "2025", "2026"},
}


def fetch(address):
    return urllib.request.urlopen(address).read().decode("utf-8")


@pytest.fixture(scope="module")
def sources(site):
    return {HOME: fetch(site), WORK: fetch(site + WORK)}


def squash(text):
    """Letters, digits, % and + only, so that markup, commas and line breaks do not matter."""
    return re.sub(r"[^\w%+]|_", "", text).lower()


def approved_copy(heading):
    """The words of one page in the approved copy, in order, without its notes to the developer."""
    parts = re.split(r"^# ", COPY.read_text(encoding="utf-8"), flags=re.M)
    [part] = [text for text in parts if text.startswith(heading)]
    part = re.sub(r"^> ?", "", part[part.index("\n## 1."):], flags=re.M)
    pieces = []
    for block in re.split(r"(```.*?```)", part, flags=re.S):
        if block.startswith("```"):
            pieces.append(block.strip("`").split("\n", 1)[1])
            continue
        lines = [line.strip() for line in block.splitlines()]
        for number, line in enumerate(lines):
            next_line = lines[number + 1] if number + 1 < len(lines) else ""
            is_note = re.fullmatch(r"\*[^*].*[^*]\*", line)
            # Column names of tables that the design does not show as tables.
            is_unused_header = next_line.startswith("|---") and re.match(r"\| (Number|Card) ", line)
            if is_note or is_unused_header or line.startswith(("## ", "|---", "Three cards:", "Progress:")):
                continue
            line = re.sub(r"\*\([^)]*\)\*|Not to scale\.", "", line)
            line = re.sub(r"^(### |\d+\. |- )", "", line)
            line = line.replace("**Expander: ", "**")
            line = re.sub(r"^(Small line|Buttons?|Under the heading|List heading|Label|Link|Chart):", "", line)
            line = re.sub(r"\]\([^)]*\)", "]", line)
            line = line.replace("**Technical details:**", "Technical details · ")
            pieces += re.split(r" · | \| |(?<=Full re-test)\. |(?<=Multiple days)\. ", line.strip("| "))
    pieces = [piece for piece in pieces if squash(piece)]
    if "Full re-test" in pieces:
        # On the home page the button sits under the text, which comes before the chart.
        chart = pieces.index("Full re-test")
        pieces.insert(chart, pieces.pop(pieces.index("See me work", chart)))
    return pieces


@pytest.mark.parametrize("path, heading", [(HOME, "Home page"), (WORK, "See me work page")])
def test_page_has_the_approved_words_in_order(open_page, path, heading):
    pieces = approved_copy(heading)
    assert len(pieces) > 50, "the approved copy could not be read"
    page = open_page(path, java_script_enabled=False)
    text = squash(page.evaluate("""() => {
        document.querySelectorAll('script, style').forEach(e => e.remove());
        return document.body.textContent;
    }"""))
    position, wrong = 0, []
    for piece in pieces:
        found = text.find(squash(piece), position)
        position = max(position, found)
        if found < 0:
            wrong.append(piece)
    assert not wrong, "missing, changed or out of order"


def test_home_page_is_short(open_page):
    """At most 480 words with the expanders closed. The hidden skip link does not count."""
    words = open_page().evaluate("""() => {
        const texts = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
        let shown = '';
        while (texts.nextNode()) {
            const parent = texts.currentNode.parentElement;
            const closed = parent.closest('details:not([open])');
            const inSummary = closed && closed.querySelector('summary').contains(parent);
            if (parent.closest('script, style, a[href="#main"]') || (closed && !inSummary)) continue;
            if (parent.getClientRects().length) shown += ' ' + texts.currentNode.data;
        }
        return shown.split(/\\s+/).filter(word => /[\\p{L}\\p{N}]/u.test(word)).length;
    }""")
    assert 200 <= words <= 480


@pytest.mark.parametrize("employer, title, dates, percentages", [
    ("State Street", "QA Automation Engineer", "July 2026 to present", {"31%", "42%"}),
    ("EdPlus at Arizona State University", "QA Automation Engineer", "November 2025 to May 2026", set()),
    ("Deloitte", "Software Verification Engineer", "September 2022 to July 2024", {"28%", "55%"}),
])
def test_each_role_has_its_own_dates_and_results(open_page, employer, title, dates, percentages):
    page = open_page()
    job = page.locator("#experience li").filter(has=page.get_by_role("heading", name=employer))
    text = " ".join(job.first.text_content().split())
    assert title in text and dates in text
    assert set(re.findall(r"\d+%", text)) == percentages


def test_every_number_is_an_approved_fact(open_page, sources):
    brief = (ROOT / "team" / "BRIEF.md").read_text(encoding="utf-8")
    for path, approved in NUMBERS.items():
        text = open_page(path, java_script_enabled=False).evaluate("""() => {
            document.querySelectorAll('script, style, main nav').forEach(e => e.remove());
            const texts = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), found = [];
            while (texts.nextNode()) found.push(texts.currentNode.data);
            return found.join(' ');
        }""")
        if path == WORK:
            text = re.sub(r"\bPart [1-5] of 5\b|\bPart [1-5]:", "", text)
        # Names such as S3, I2C and ESP32 are not numbers.
        numbers = set(re.findall(r"(?<![\w.,])\d+(?:[.,]\d+)*[%+]?(?![\w%])", text))
        assert numbers <= approved, "a number without support"
        assert approved <= numbers, "a result is missing"
        assert [number for number in approved if number not in brief] == []
    for text in sources.values():
        assert not re.search(r"\b88\s?(%|percent)", text)
        assert "not to scale" not in text.lower()


def test_edplus_story_matches_the_brief(open_page):
    text = " ".join(open_page(WORK, java_script_enabled=False).get_by_role("main").text_content().split())
    for fact in [
        "EdPlus at Arizona State University", "November 2025 to May 2026", "Playwright, TypeScript and Python",
        "Chromium, Firefox and WebKit", "multiple days to 2 hours", "Zero critical P1 defects",
        "35% more efficient", "31% fewer trade settlement defects",
    ]:
        assert fact in text, fact


def test_nothing_of_the_login_case_is_left(sources, site):
    """The made-up case left the site (D34). Reads the pages, their styles and their scripts, comments included."""
    files = {**sources, "robots.txt": fetch(site + "robots.txt"), "sitemap.xml": fetch(site + "sitemap.xml")}
    try:
        fetch(site + MISSING)
    except urllib.error.HTTPError as error:
        files["404"] = error.read().decode("utf-8")
    for page in [*sources.values(), files["404"]]:
        for name in re.findall(r'(?:href|src)="([^":]+\.(?:css|js|svg))"', page):
            files[name] = fetch(urllib.parse.urljoin(site, name))
    assert len(files) >= 7
    traces = (r"made.up|sample case|see me test|login|\blocked|lockout|DEMO-\d|ACCOUNT_LOCKED|@example\.com"
              r"|build 4[12]|14:0[25]:|\b9001\b|release or hold")
    found = {name: sorted(set(re.findall(traces, text, re.I))) for name, text in files.items()}
    assert {name: words for name, words in found.items() if words} == {}
    with pytest.raises(urllib.error.HTTPError):
        fetch(site + "login-bug.html")


def test_jargon_from_the_mock_is_gone(sources):
    """GAP-D06: labels that mean little to a recruiter."""
    jargon = ["requirements ingestion", "state repair", "boundary decoupling", "go / no-go", "service layer",
              "workspace navigation"]
    assert [words for words in jargon if words in sources[WORK].lower()] == []


def test_toolkit_lists_every_skill_in_the_brief(open_page):
    brief = (ROOT / "team" / "BRIEF.md").read_text(encoding="utf-8")
    skills = re.search(r"^## Skills\n(.+)", brief, re.M)[1]
    page = open_page(WORK)
    place = page.locator("section", has=page.get_by_role("heading", name="My testing toolkit")).last
    toolkit = squash(place.text_content())
    names = [name for group in skills.rstrip(".").split(". ") for name in re.split(r"[,()]", group.split(": ")[1])]
    assert len(names) > 40
    assert [name for name in names if squash(name) not in toolkit] == []


def test_outbound_links_are_exactly_the_approved_ones(sources):
    links = {path: set(re.findall(r'<a\s[^>]*?href="(https?:[^"]+)"', text)) for path, text in sources.items()}
    assert links == LINKS


def test_contact_links_are_real_links(open_page):
    page = open_page()
    for place, name, address in [
        ("main > :first-child", "LinkedIn", LINKEDIN), ("#contact", "LinkedIn", LINKEDIN), ("#contact", "GitHub", GITHUB),
    ]:
        link = page.locator(place).get_by_role("link", name=name)
        assert link.get_attribute("href") == address
        assert link.get_attribute("aria-disabled") is None
    closing_link = open_page(WORK).get_by_role("main").get_by_role("link", name="LinkedIn")
    assert closing_link.get_attribute("href") == LINKEDIN


def test_links_inside_the_site_lead_somewhere(sources, site):
    """Every link between and within the pages, including the 404 page at a nested address."""
    missing = site + MISSING
    with pytest.raises(urllib.error.HTTPError) as error:
        fetch(missing)
    pages = {site + path: text for path, text in sources.items()} | {missing: error.value.read().decode("utf-8")}
    broken = []
    for address, text in pages.items():
        for link in re.findall(r'<a\s[^>]*?href="([^"]*)"', text):
            target, _, anchor = urllib.parse.urljoin(address, html.unescape(link)).partition("#")
            if not target.startswith(site):
                continue
            try:
                found = pages.get(target) or fetch(target)
            except urllib.error.HTTPError:
                found = ""
            if not found or (anchor and anchor != "top" and not re.search(rf'\sid="?{re.escape(anchor)}"?[\s>]', found)):
                broken.append(f"{link} on {address}")
    assert not broken


def test_home_page_leads_to_the_right_place_on_the_work_page(open_page):
    for name, heading in [("See my full testing toolkit", "My testing toolkit"), ("See my public code", "Code you can open"),
                          ("Read the full story", "What you get when you hire me")]:
        page = open_page()
        page.get_by_role("main").get_by_role("link", name=name).click()
        page.wait_for_url(f"**/{WORK}*")
        top = page.get_by_role("heading", name=heading).bounding_box()["y"]
        assert 0 <= top < 500, f"{name} does not lead to {heading}"


@pytest.mark.parametrize("width, height", [(1440, 900), (375, 812)])
@pytest.mark.parametrize("path", [HOME, WORK])
def test_every_internal_link_lands_where_it_says(open_page, site, path, width, height):
    """BUG-15. Clicks each link that is on screen, in the menu, or at a part, and looks at where it leads."""
    page = open_page(path, width, height)
    internal = """() => [...document.querySelectorAll('a[href]')].map((link, number) => ({ number, href: link.getAttribute('href'),
        menu: !!link.closest('header'), name: link.textContent.trim().replace(/\\s+/g, ' ') })).filter(link => !/^https?:/.test(link.href))"""
    links = page.evaluate(internal)
    assert len(links) > 10
    wrong, clicked = [], 0
    for link in links:
        page.goto(site + path)
        target = page.locator("a[href]").nth(link["number"])
        if not target.is_visible():
            # The menu, or the list of parts.
            folded = page.locator("header" if link["menu"] else "main nav").locator("details:not([open]) > summary")
            if folded.count() and folded.first.is_visible():
                folded.first.click()
        if not target.is_visible():
            continue  # The other width's menu, or a button of a part that is closed.
        # From the bottom of the page, so that staying there is not mistaken for arriving.
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        if link["href"] == "#main":
            target.press("Enter")  # The skip link shows on focus only.
        else:
            target.click()
        clicked += 1
        expected = urllib.parse.urljoin(site + path, link["href"])
        page.wait_for_url(lambda url: url.split("#")[0].replace("index.html", "") == expected.split("#")[0], timeout=5000)
        page.wait_for_timeout(150)
        fragment = urllib.parse.urlsplit(expected).fragment
        place = page.evaluate("""id => {
            const e = id && document.getElementById(id);
            const end = Math.ceil(scrollY + innerHeight) >= document.documentElement.scrollHeight - 2;
            return { y: scrollY, end, found: !!e, top: e ? e.getBoundingClientRect().top : 0 };
        }""", fragment)
        if fragment in ("", "top"):
            right = place["y"] == 0
        else:
            right = place["found"] and (-80 <= place["top"] <= 160 or (place["end"] and 0 <= place["top"] < height))
        if not right:
            wrong.append((link["name"], link["href"], place))
    assert clicked > 8
    assert not wrong


def test_back_to_home_and_the_name_open_the_top_of_the_home_page(open_page, site):
    """BUG-15, found by the owner: two links at the end of the page led to different places on the home page."""
    for place, name in [("main", "Back to home"), ("header", "Sakshi Patil")]:
        page = open_page(WORK)
        page.locator(place).get_by_role("link", name=name).click()
        page.wait_for_url(site)
        assert page.evaluate("scrollY") == 0
    footer = open_page(WORK).locator("footer").get_by_role("link")
    assert [(link.inner_text(), link.get_attribute("href")) for link in footer.all()] == [("Back to top", "#top")]


def test_addresses_in_both_pages_are_relative(sources):
    for text in sources.values():
        assert re.findall(r'<(?:a|link|script|img)\s[^>]*?(?:href|src)="(/[^"]*)"', text) == []


@pytest.mark.parametrize("anchor", ["case", "reporting", "ai", "background", "robotics",
                                    "results", "experience", "projects", "contact"])
def test_links_to_the_first_version_still_lead_somewhere(open_page, anchor):
    """The first version was public, so people may have saved links to its sections."""
    page = open_page("#" + anchor)
    page.wait_for_timeout(300)  # a script may send the visitor on
    assert page.evaluate("location.hash.length > 1 && !!document.getElementById(location.hash.slice(1))")


@pytest.mark.parametrize("path, heading", [(HOME, "Home page"), (WORK, "See me work page")])
def test_metadata(sources, site, path, heading):
    source, copy = sources[path], COPY.read_text(encoding="utf-8").split(f"\n# {heading}")[1]
    title, description = [re.search(rf"^\*{name}:\* (.+)$", copy, re.M)[1] for name in ("Title", "Description")]
    text = html.unescape(source)
    assert f"<title>{title}</title>" in text
    assert f'<meta name="description" content="{description}">' in text
    for wanted in [
        '<html lang="en"',
        f'<link rel="canonical" href="{ADDRESS}{path}">',
        f'property="og:image" content="{ADDRESS}assets/social.png"',
        f'property="og:url" content="{ADDRESS}{path}"',
        'property="og:image:alt"',
        'name="twitter:card" content="summary_large_image"',
    ]:
        assert wanted in text
    assert f"<loc>{ADDRESS}{path}</loc>" in fetch(site + "sitemap.xml")


def test_person_data_and_social_image(sources, site):
    person = json.loads(re.search(r'application/ld\+json">(.*?)</script>', sources[HOME], re.S)[1])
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
