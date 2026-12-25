"""The "See me work" page: the label, the story, and the workspace with five parts."""
import re

import pytest

from conftest import HOME, PARTS, WORK, go_to_part, part_id

TITLES = [
    "Cover the student steps", "Test in three browser engines", "Check code changes", "Use AI to help", "Find the cause",
]
TAKEAWAYS = [
    "I built automated tests for the steps students depend on.",
    "The same steps have to work in different browsers, so I ran the tests in three browser engines.",
    "Automatic checks tested code changes before they were accepted, and urgent fixes too.",
    "I designed and integrated an AI agent that suggests unusual cases to test and helps keep tests up to date.",
    "I wrote down the cause of problems with the evidence, and worked with engineers to fix them.",
]
LABEL = "Real work. Described without employer data, screens or code."
FOCUSED = "document.activeElement === document.body ? '' : document.activeElement.textContent.trim()"


def shown(page):
    return [number for number, part in enumerate(page.locator(PARTS).all(), 1) if part.is_visible()]


def expect_part(page, number):
    """One part shows, it is the right one, and focus is on its title."""
    page.wait_for_function(f"({FOCUSED}).startsWith('Part {number}: ')")
    assert shown(page) == [number]
    assert page.locator(PARTS).nth(number - 1).get_by_text(f"Part {number} of 5").is_visible()


def test_first_visit_starts_at_part_1_and_takes_no_focus(open_page):
    page = open_page(WORK)
    assert shown(page) == [1]
    assert page.evaluate(FOCUSED) == ""
    assert page.evaluate("scrollY") == 0


def test_back_and_next_visit_every_part(open_page):
    page = open_page(WORK)
    last = 5

    def move(number, name):
        return page.locator(PARTS).nth(number - 1).get_by_role("link", name=name, exact=True)

    assert move(1, "Back").count() == 0
    for number in range(1, last):
        move(number, "Next").click()
        expect_part(page, number + 1)
    assert move(last, "Next").count() == 0
    for number in range(last, 1, -1):
        move(number, "Back").click()
        expect_part(page, number - 1)


def test_part_list_opens_any_part(open_page):
    page = open_page(WORK)
    last = 5
    links = page.get_by_role("navigation", name="How I did it").get_by_role("link")
    for text, title in zip(links.all_text_contents(), TITLES, strict=True):
        assert title in text
    for number in [last, 2, last - 1, 1]:
        links.nth(number - 1).click()
        expect_part(page, number)
    links.first.click()  # already open: the address does not change
    expect_part(page, 1)


def test_part_list_on_a_phone(open_page):
    page = open_page(WORK, 375, 812)
    last = 5
    folded = page.get_by_role("navigation", name="How I did it").locator("details")
    bar = folded.locator("summary")
    assert "Part 1 of 5" in bar.inner_text()
    assert folded.get_attribute("open") is None, "the list starts closed"
    bar.click()
    folded.get_by_role("link", name=TITLES[-1]).click()
    expect_part(page, last)
    assert folded.get_attribute("open") is None, "the list stays open after a choice"
    assert "Part 5 of 5" in bar.inner_text()


def test_part_links_and_browser_back(open_page):
    first = open_page(WORK)
    names = [part_id(first, number) for number in range(1, 6)]
    page = open_page(f"{WORK}#{names[3]}")
    assert shown(page) == [4]
    page.locator(PARTS).nth(3).get_by_role("link", name="Next", exact=True).click()
    expect_part(page, 5)
    assert page.url.endswith("#" + names[4])
    go_to_part(page, 1)
    for move, number in [("back", 5), ("back", 4), ("forward", 5)]:
        page.evaluate(f"history.{move}()")
        page.wait_for_function(f"location.hash === '#{names[number - 1]}'")
        page.locator(PARTS).nth(number - 1).wait_for(state="visible")
        assert shown(page) == [number]
    # Last, because Playwright's Firefox cannot go back past a reload, even on a page without scripts.
    page.reload()
    assert shown(page) == [5]


def test_quick_reload_stays_at_the_part(open_page):
    """BUG-17. WebKit went back to the top after a reload straight after opening the link."""
    page = open_page(WORK, 1366, 625)
    page.goto(page.url.split("#")[0] + "#" + part_id(page, 4))
    page.reload()
    page.wait_for_timeout(500)
    assert shown(page) == [4]
    assert -5 <= page.locator(PARTS).nth(3).bounding_box()["y"] < 400


def test_other_links_leave_the_parts_alone(open_page):
    page = open_page(WORK)
    go_to_part(page, 2)
    page.evaluate("location.hash = '#toolkit'")
    page.wait_for_timeout(200)
    assert shown(page) == [2]
    direct = open_page(WORK + "#toolkit")
    assert shown(direct) == [1]
    assert 0 <= direct.locator("#toolkit").bounding_box()["y"] < 200, "the link does not lead to the toolkit"


def test_each_part_has_its_title_takeaway_and_one_closed_expander(open_page):
    page = open_page(WORK)
    styles = set()
    assert page.locator(PARTS).count() == 5
    for number, (title, takeaway) in enumerate(zip(TITLES, TAKEAWAYS), 1):
        go_to_part(page, number)
        part = page.locator(PARTS).nth(number - 1)
        assert part.locator("h3").first.inner_text() == f"Part {number}: {title}"
        text = " ".join(part.inner_text().split())
        assert [words for words in TAKEAWAYS if words in text] == [takeaway], f"part {number}"
        assert part.locator("details").count() == 1 and part.locator("details[open]").count() == 0, f"part {number}"
        styles.add(part.locator("h3").first.evaluate("e => getComputedStyle(e).font"))
    assert len(styles) == 1, "part titles differ in size"


# The label may have a short version for small screens, next to the full one.
LABEL_BOXES = """() => [...document.querySelectorAll('main aside, main aside + [aria-hidden=true]')]
    .filter(e => /real work/i.test(e.textContent) && e.getClientRects().length).map(e => e.getBoundingClientRect())"""


@pytest.mark.parametrize("width, height", [(1440, 900), (768, 1024), (375, 812)])
def test_label_stays_through_the_story_only(open_page, width, height):
    page = open_page(WORK, width, height)
    assert page.locator("main aside").filter(has_text=LABEL).count() == 1

    def in_view():
        return any(box["top"] >= -1 and box["bottom"] <= height for box in page.evaluate(LABEL_BOXES))

    missing = []
    for number in [2, 3, 4, 5, 1]:
        go_to_part(page, number)
        part = page.locator(PARTS).nth(number - 1)
        part.locator("summary").click()
        for end in ["start", "end"]:
            part.evaluate("(e, end) => e.scrollIntoView({ block: end })", end)
            if not in_view():
                missing.append(f"part {number}, {end}")
    page.get_by_role("heading", name="At my other jobs").evaluate("e => e.scrollIntoView()")
    if not in_view():
        missing.append("Results")
    assert not missing, "the label is out of view"

    code = page.locator("section", has=page.get_by_role("heading", name="Code you can open")).last
    # Read both positions in one call: with two calls, the page can still be scrolling in between.
    covered = []
    for above in [300, 100, 60, 30, 10, 0]:
        code.evaluate("(e, above) => window.scrollTo(0, e.getBoundingClientRect().top + scrollY - above)", above)
        boxes, top = code.evaluate(f"e => [({LABEL_BOXES})(), e.getBoundingClientRect().top]")
        covered += [(above, box["bottom"], top) for box in boxes if box["bottom"] > top + 1]
    assert not covered, "the label covers the public code (distance, label bottom, section top)"


def test_label_scrolls_away_in_a_very_low_window(open_page):
    page = open_page(WORK, 640, 400)
    sticky = """() => [...document.querySelectorAll('main aside, main aside + [aria-hidden=true]')]
        .filter(e => e.getClientRects().length && ['sticky', 'fixed'].includes(getComputedStyle(e).position)).length"""
    assert page.evaluate(sticky) == 0


@pytest.mark.parametrize("path", [HOME, WORK])
def test_print_shows_everything_and_no_controls(open_page, path):
    page = open_page(path, color_scheme="dark")
    if path == WORK:
        go_to_part(page, 2)
    closed = """() => [...document.querySelectorAll('main details')]
        .filter(expander => !expander.open && !expander.closest('nav')).length"""
    before = page.evaluate(closed)
    page.emulate_media(media="print")
    page.evaluate("window.dispatchEvent(new Event('beforeprint'))")
    assert before > 0 and page.evaluate(closed) == 0
    assert page.locator("header button:visible, nav:visible").count() == 0
    assert page.evaluate("getComputedStyle(document.body).backgroundColor") in ("rgb(255, 255, 255)", "rgba(0, 0, 0, 0)")
    assert page.evaluate("getComputedStyle(document.querySelector('h1')).color") == "rgb(21, 21, 46)"
    if path == WORK:
        assert shown(page) == [1, 2, 3, 4, 5]
        assert page.locator(PARTS).get_by_role("link", name=re.compile("^(Back|Next)$")).count() == 0

    page.evaluate("window.dispatchEvent(new Event('afterprint'))")
    page.emulate_media(media="screen")
    assert page.evaluate(closed) == before
    if path == WORK:
        assert shown(page) == [2]
