"""Keyboard, focus, structure, contrast and target size."""
import re

import pytest

from conftest import COLOURS, HOME, MISSING, PARTS, WORK, go_to_part, open_everything

LOW_CONTRAST = "() => {" + COLOURS + """
  return [...document.querySelectorAll('body *')].filter(e =>
      e.getClientRects().length && [...e.childNodes].some(n => n.nodeType === 3 && n.data.trim()))
    .map(e => [contrast(parse(getComputedStyle(e).color), background(e)), e.textContent.trim().slice(0, 40)])
    .filter(([ratio]) => ratio < 4.5);
}"""

# What a person sees of the focused item. Null at the end of the page, or at an item seen before.
FOCUS = "() => {" + COLOURS + """
  const e = document.activeElement;
  if (!e || e === document.body || e === document.documentElement) return null;
  window.visited ??= new Set();
  if (window.visited.has(e)) return null;
  window.visited.add(e);
  const box = e.getBoundingClientRect(), style = getComputedStyle(e);
  let top = 0;
  for (const other of document.querySelectorAll('body *')) {
    if (!['sticky', 'fixed'].includes(getComputedStyle(other).position)) continue;
    if (other.contains(e) || e.contains(other)) continue;
    const cover = other.getBoundingClientRect();
    if (cover.height && cover.left < box.right && cover.right > box.left && cover.top <= 1) top = Math.max(top, cover.bottom);
  }
  const shown = Math.min(box.bottom, innerHeight) - Math.max(box.top, top);
  return {
    name: (e.getAttribute('aria-label') || e.textContent || e.id).trim().replace(/\\s+/g, ' ').slice(0, 30),
    shown: Math.max(0, shown / Math.min(box.height, innerHeight - top)),
    outlined: style.outlineStyle !== 'none' && parseFloat(style.outlineWidth) >= 2,
    contrast: contrast(parse(style.outlineColor), background(e.parentElement)),
  };
}"""

SCREENS = [(1366, 625), (375, 812)]


def walk(page, key):
    """Presses one key until focus leaves the page or comes round again. Returns every stop."""
    page.evaluate("window.visited = new Set()")
    stops = []
    for _ in range(120):
        page.keyboard.press(key)
        page.evaluate("new Promise(done => requestAnimationFrame(() => requestAnimationFrame(done)))")
        stop = page.evaluate(FOCUS)
        if stop is None:
            break
        stops.append(stop)
    return stops


def walk_both_ways(page):
    stops = walk(page, "Tab")
    page.evaluate("""() => {
        const items = [...document.querySelectorAll('footer a')];
        scrollTo(0, document.body.scrollHeight);
        items.at(-1).focus();
    }""")
    return stops + walk(page, "Shift+Tab")


@pytest.mark.parametrize("path", [HOME, WORK, MISSING])
def test_structure(open_page, path):
    page = open_page(path)
    levels = page.evaluate("[...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].map(h => +h.tagName[1])")
    assert levels.count(1) == 1 and levels[0] == 1
    assert all(after - before <= 1 for before, after in zip(levels, levels[1:]))
    assert page.locator("html").get_attribute("lang") == "en"
    for role in ["banner", "main"] + ([] if path == MISSING else ["contentinfo"]):
        assert page.get_by_role(role).count() == 1, role
    names = page.evaluate("[...document.querySelectorAll('[id]')].map(e => e.id)")
    assert len(names) == len(set(names)), "an id is used twice"


@pytest.mark.parametrize("theme", ["light", "dark"])
@pytest.mark.parametrize("path", [HOME, WORK, MISSING])
def test_text_contrast(open_page, engine, path, theme):
    if engine != "chromium":
        pytest.skip("computed colours are the same in every browser")
    page = open_page(path, color_scheme=theme)
    open_everything(page)
    assert page.evaluate(LOW_CONTRAST) == []


@pytest.mark.parametrize("theme", ["light", "dark"])
@pytest.mark.parametrize("path", [HOME, WORK, MISSING])
def test_every_control_shows_focus(open_page, engine, path, theme):
    """Outlined in a colour that stands out, and never fully hidden (WCAG 2.2 AA, 2.4.11)."""
    page = open_page(path, 1366, 625, color_scheme=theme)
    stops = walk_both_ways(page) if path != MISSING else walk(page, "Tab")
    # On Windows, Playwright's WebKit skips links when Tab is pressed, as Safari does by default.
    assert len(stops) >= (1 if engine == "webkit" else 3)
    assert [s for s in stops if not (s["shown"] > 0 and s["outlined"] and s["contrast"] >= 3)] == []


@pytest.mark.parametrize("width, height", SCREENS)
@pytest.mark.parametrize("path, part", [(HOME, None), (WORK, 1), (WORK, 2), (WORK, 5)])
def test_focused_item_is_not_partly_covered(open_page, path, part, width, height):
    """BUG-13. 1366x625 is about what a browser window leaves on a 1366x768 laptop."""
    page = open_page(path, width, height)
    if part:
        go_to_part(page, part)
        page.locator(PARTS).nth(part - 1).locator("summary").click()
    stops = walk_both_ways(page)
    assert [f"{s['name']}: {s['shown']:.0%} in view" for s in stops if s["shown"] < 0.98] == []


@pytest.mark.parametrize("width, height", SCREENS)
def test_opened_part_title_is_not_covered(open_page, width, height):
    """Moving to a part puts focus on its title, clear of the label that stays in view."""
    page = open_page(WORK, width, height)
    covered = []
    for number in [2, 3, 4, 5, 1]:
        go_to_part(page, number)
        page.wait_for_function(f"document.activeElement.textContent.trim().startsWith('Part {number}: ')")
        if page.evaluate(FOCUS)["shown"] < 0.98:
            covered.append(number)
    assert not covered


def test_keyboard_only(open_page):
    """Next, an expander and Back, without a mouse."""
    page = open_page(WORK)
    first, second = page.locator(PARTS).nth(0), page.locator(PARTS).nth(1)
    first.get_by_role("link", name="Next").focus()
    page.keyboard.press("Enter")
    page.wait_for_function("document.activeElement.textContent.trim().startsWith('Part 2: ')")
    expander = second.locator("details")
    expander.locator("summary").focus()
    page.keyboard.press("Enter")
    assert expander.get_attribute("open") is not None
    page.keyboard.press("Space")
    assert expander.get_attribute("open") is None
    second.get_by_role("link", name="Back").focus()
    page.keyboard.press("Enter")
    page.wait_for_function("document.activeElement.textContent.trim().startsWith('Part 1: ')")


def test_screen_reader_names(open_page):
    page = open_page(WORK)
    parts = page.get_by_role("navigation", name="How I did it")
    assert parts.get_by_role("link").count() == 5
    current = parts.locator("[aria-current=step]")
    for number in range(1, 6):
        go_to_part(page, number)
        part = page.locator(PARTS).nth(number - 1)
        assert current.count() == 1 and current.get_attribute("href") == "#" + part.get_attribute("id")
        title = part.locator("h3").first.inner_text()
        assert page.get_by_role("region", name=title, exact=True).count() == 1, "the part is not named by its title"


@pytest.mark.parametrize("path", [HOME, WORK])
def test_skip_link_and_menu(open_page, path):
    page = open_page(path, 375, 812)
    skip = page.get_by_role("link", name="Skip to content")
    skip.focus()
    box = skip.bounding_box()
    assert box["x"] >= 0 and box["y"] >= 0 and box["height"] >= 24, "the skip link does not appear on focus"
    page.keyboard.press("Enter")
    page.wait_for_function("location.hash && !!document.querySelector(location.hash).closest('main')")

    menu = page.locator("header details")
    menu.locator("summary").focus()
    page.keyboard.press("Enter")
    names = [link.inner_text().strip() for link in menu.locator("a:visible").all()]
    assert names == ["Results", "Experience", "See me work", "Projects", "Skills", "Contact"]
    page.keyboard.press("Escape")
    assert menu.locator("a:visible").count() == 0
    assert page.evaluate("document.activeElement.tagName") == "SUMMARY", "focus is lost when the menu closes"
    menu.locator("summary").click()
    menu.get_by_role("link", name="Contact").click()
    page.wait_for_url("**#contact")
    assert page.locator("header details[open]").count() == 0


@pytest.mark.parametrize("width", [320, 1024, 1440])
def test_header_is_the_same_on_both_pages(open_page, width):
    headers = [open_page(path, width).locator("header").first for path in (HOME, WORK)]
    sizes = [header.bounding_box()["height"] for header in headers]
    assert abs(sizes[0] - sizes[1]) < 1 and max(sizes) < 100, "the menu wraps or differs"
    names = [[text.strip() for text in header.locator("a").all_text_contents()] for header in headers]
    assert names[0] == names[1]


@pytest.mark.parametrize("width", [375, 1440])
@pytest.mark.parametrize("path", [HOME, WORK, MISSING])
def test_see_me_work_looks_like_every_other_menu_item(open_page, path, width):
    """The owner asked for no highlight. The current page is marked in the code only."""
    page = open_page(path, width)
    if width < 1024:
        page.locator("header details summary").click()
    names = ["Results", "Experience", "See me work", "Projects", "Skills", "Contact"]
    links = [page.locator("header a:visible").filter(has_text=re.compile(rf"^\s*{name}\s*$")) for name in names]
    looks = [link.evaluate("""e => {
        const s = getComputedStyle(e), box = e.getBoundingClientRect();
        return [s.color, s.backgroundColor, s.backgroundImage, s.border, s.borderRadius, s.boxShadow, s.font, s.padding,
                s.textDecorationLine, getComputedStyle(e, '::before').content, getComputedStyle(e, '::after').content,
                e.querySelectorAll('svg, img').length, Math.round(box.height)].join(' | ');
    }""") for link in links]
    assert set(looks) == {looks[0]}
    current = page.locator("[aria-current=page]:visible").all_inner_texts()
    assert [text.strip() for text in current] == (["See me work"] if path == WORK else [])


@pytest.mark.parametrize("path", [HOME, WORK, MISSING])
@pytest.mark.parametrize("width", [375, 1440])
def test_target_size(open_page, path, width):
    """Controls are at least 44px high. A link in a sentence has a line of at least 24px."""
    page = open_page(path, width)
    open_everything(page)
    small = page.evaluate("""() => [...document.querySelectorAll('a, button, summary')]
        .filter(e => e.getClientRects().length && !e.closest('a[href="#main"]'))
        .map(e => {
            const box = e.getBoundingClientRect(), style = getComputedStyle(e);
            const control = e.matches('button, summary, nav a, #contact a');
            const height = style.display === 'inline' ? Math.max(box.height, parseFloat(style.lineHeight) || 0) : box.height;
            return [e.textContent.trim().slice(0, 40), box.width, height, control ? 44 : 24];
        })
        .filter(([, width, height, least]) => width < 23.5 || height < least - .5)""")
    assert small == []
