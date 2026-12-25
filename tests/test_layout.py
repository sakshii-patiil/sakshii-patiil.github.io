"""No sideways scrolling and nothing cut off, from a small phone to a desktop."""
import pytest

from conftest import HOME, MISSING, WORK, go_to_part, open_everything

# 720x450 is a 1440x900 window at 200% zoom. 320x256 is a 1280x1024 window at 400%.
SIZES = [(320, 256), (375, 812), (720, 450), (768, 1024), (1024, 768), (1440, 900)]

# Only code may scroll sideways, and only inside its own block.
PROBLEMS = """() => {
  const width = document.documentElement.clientWidth;
  const scrolls = e => ['auto', 'scroll'].includes(getComputedStyle(e).overflowX);
  const scroller = e => { for (; e && e !== document.body; e = e.parentElement) if (scrolls(e)) return e; };
  const problems = [...document.querySelectorAll('body *')].filter(e => {
    const box = e.getBoundingClientRect(), style = getComputedStyle(e), area = scroller(e);
    if (e.closest('details:not([open]) > :not(summary), thead, svg *') || box.width <= 1 || style.clipPath !== 'none') return false;
    if (area && area !== e) return false;
    if (area) return box.right > width + 1 || (e.scrollWidth > e.clientWidth + 1 && !e.matches('pre, :has(pre)'));
    const spills = style.display !== 'inline' && e.scrollWidth > e.clientWidth + 1;
    return box.right > width + 1 || box.left < -1 && !e.matches('a[href="#main"]') || spills;
  }).map(e => `${e.tagName}.${e.className.baseVal ?? e.className}: ${e.textContent.trim().slice(0, 30)}`);
  if (document.documentElement.scrollWidth > width) problems.push('page scrolls sideways');
  return problems;
}"""


@pytest.mark.parametrize("width, height", SIZES)
@pytest.mark.parametrize("path", [HOME, WORK, MISSING])
def test_page_fits(open_page, path, width, height):
    page = open_page(path, width, height)
    assert page.evaluate(PROBLEMS) == [], "as opened"
    if path == WORK:
        for number in range(2, 6):
            go_to_part(page, number)
            assert page.evaluate(PROBLEMS) == [], f"part {number}"
    open_everything(page)
    assert page.evaluate(PROBLEMS) == [], "with everything open"


@pytest.mark.parametrize("width", [320, 1440])
@pytest.mark.parametrize("path", [HOME, WORK])
def test_page_fits_without_javascript(open_page, path, width):
    page = open_page(path, width, java_script_enabled=False)
    assert page.evaluate(PROBLEMS) == []


@pytest.mark.parametrize("path", [HOME, WORK])
def test_open_menu_fits_a_small_phone(open_page, path):
    page = open_page(path, 320, 568)
    page.locator("header details summary").click()
    assert page.evaluate(PROBLEMS) == []
