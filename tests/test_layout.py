"""No sideways scrolling and nothing cut off, from a small phone to a desktop."""
import pytest

from conftest import go_to_stage

# 720x450 is a 1440x900 window at 200% zoom.
SIZES = [(320, 700), (375, 812), (720, 450), (768, 1024), (1440, 900)]

PROBLEMS = """() => {
  const width = document.documentElement.clientWidth;
  const skip = '.menu:not([open]) nav, .site-header .container, .lane-track, .next-name, .skip-link, pre *, svg *';
  const problems = [...document.querySelectorAll('body *')].filter(e => {
    const box = e.getBoundingClientRect(), style = getComputedStyle(e);
    if (e.closest(skip) || e.closest('thead') || !box.width || style.clipPath !== 'none') return false;
    const spills = e.tagName !== 'PRE' && style.display !== 'inline' && e.scrollWidth > e.clientWidth + 1;
    return box.right > width + 1 || spills;
  }).map(e => `${e.tagName}.${e.className}`);
  if (document.documentElement.scrollWidth > width) problems.push('page scrolls sideways');
  return problems;
}"""


@pytest.mark.parametrize("width, height", SIZES)
def test_every_stage_fits(open_page, width, height):
    page = open_page(width=width, height=height)
    for number in range(1, 10):
        go_to_stage(page, number)
        assert page.evaluate(PROBLEMS) == [], f"stage {number}"


@pytest.mark.parametrize("width, height", SIZES)
def test_404_and_no_javascript_fit(open_page, width, height):
    assert open_page("missing/page", width, height).evaluate(PROBLEMS) == []
    assert open_page("", width, height, java_script_enabled=False).evaluate(PROBLEMS) == []
