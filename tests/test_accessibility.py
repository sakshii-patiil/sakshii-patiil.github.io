"""Keyboard, focus, structure, contrast and target size."""
import pytest

from conftest import go_to_stage

# Relative luminance and contrast ratio from WCAG 2.2, on computed colours.
LOW_CONTRAST = """() => {
  const parse = c => { const n = c.match(/[\\d.]+/g).map(Number); return n.length < 4 ? [...n, 1] : n; };
  const light = c => c.slice(0, 3)
    .map(v => (v /= 255) <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4)
    .reduce((sum, v, i) => sum + v * [.2126, .7152, .0722][i], 0);
  const background = e => {
    for (; e; e = e.parentElement) {
      const c = parse(getComputedStyle(e).backgroundColor);
      if (c[3]) return c;
    }
    return [255, 255, 255];
  };
  return [...document.querySelectorAll('body *')].filter(e =>
      e.getClientRects().length && [...e.childNodes].some(n => n.nodeType === 3 && n.data.trim()))
    .map(e => {
      const [a, b] = [light(parse(getComputedStyle(e).color)), light(background(e))].sort((x, y) => y - x);
      return [(a + .05) / (b + .05), e.textContent.trim().slice(0, 40)];
    })
    .filter(([ratio]) => ratio < 4.5);
}"""

FOCUS = """() => {
  const e = document.activeElement, box = e.getBoundingClientRect(), style = getComputedStyle(e);
  const header = document.querySelector('.site-header');
  const label = innerWidth < 1024 ? '.case .sample-lead' : '.case .sample-label';
  let top = e.closest('.site-header, .skip-link') ? 0 : header.offsetHeight;
  // Inside the case, the sample label also stays in place, below the header.
  if (e.closest('.case')) top = Math.max(top, document.querySelector(label).getBoundingClientRect().bottom);
  return {
    name: (e.getAttribute('aria-label') || e.textContent || e.id).trim().slice(0, 30),
    seen: box.bottom > top && box.top < innerHeight,
    outlined: style.outlineStyle !== 'none' && parseFloat(style.outlineWidth) >= 2,
  };
}"""


def test_structure(open_page):
    page = open_page()
    levels = page.evaluate("[...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].map(h => +h.tagName[1])")
    assert levels.count(1) == 1
    assert all(after - before <= 1 for before, after in zip(levels, levels[1:]))
    for role in ["banner", "main", "contentinfo"]:
        assert page.get_by_role(role).count() == 1
    broken = "[...document.querySelectorAll('a[href^=\"#\"]')].filter(a => !document.querySelector(a.hash)).length"
    assert page.evaluate(broken) == 0


@pytest.mark.parametrize("theme", ["light", "dark"])
def test_text_contrast(open_page, engine, theme):
    if engine != "chromium":
        pytest.skip("computed colours are the same in every browser")
    page = open_page(color_scheme=theme)
    for number in range(1, 10):
        go_to_stage(page, number)
        if number in (2, 8):
            page.locator(".decision:visible").get_by_role("button", name="Show the answer").click()
        assert page.evaluate(LOW_CONTRAST) == []


@pytest.mark.parametrize("width, height", [(1366, 625), (375, 812)])
def test_focus_is_always_visible(open_page, engine, width, height):
    """1366x625 is about what a browser window leaves on a 1366x768 laptop."""
    page = open_page(width=width, height=height)
    page.locator("#main").focus()
    lost = []
    # On Windows, Playwright's WebKit skips links when Tab is pressed, as Safari does by default.
    count = 12 if engine == "webkit" else 28
    for key in ["Tab", "Shift+Tab"]:
        for _ in range(count):
            page.keyboard.press(key)
            page.wait_for_timeout(30)
            focus = page.evaluate(FOCUS)
            if page.evaluate("document.activeElement !== document.body") and not (focus["seen"] and focus["outlined"]):
                lost.append(f"{key}: {focus['name']}")
    assert not lost


def test_keyboard_only_decision(open_page):
    page = open_page()
    page.locator(".stage:visible .next").focus()
    page.keyboard.press("Enter")
    page.keyboard.press("Tab")
    page.keyboard.press("Space")
    page.keyboard.press("ArrowDown")
    assert page.evaluate(FOCUS)["outlined"], "the focus outline disappears after an arrow key"
    page.keyboard.press("Tab")
    page.keyboard.press("Enter")
    assert "Biggest risk" in page.locator(".option-result:visible").inner_text()


def test_skip_link_and_menu(open_page):
    page = open_page(width=375, height=812)
    page.locator(".skip-link").focus()
    page.keyboard.press("Enter")
    page.wait_for_function("document.activeElement.id === 'main'")
    page.locator(".menu summary").focus()
    page.keyboard.press("Enter")
    assert page.locator(".menu nav a:visible").count() == 9
    page.keyboard.press("Escape")
    assert page.locator(".menu nav a:visible").count() == 0


def test_targets_are_at_least_24px(open_page):
    page = open_page()
    go_to_stage(page, 8)
    small = page.evaluate("""() => [...document.querySelectorAll('a, button, input, summary')]
        .filter(e => e.getClientRects().length)
        .map(e => [e.textContent.trim(), e.getBoundingClientRect()])
        .filter(([, box]) => box.width < 24 || box.height < 24)
        .map(([name, box]) => `${name}: ${Math.round(box.height)}px high`)""")
    assert not small
