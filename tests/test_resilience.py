"""Themes, missing scripts, blocked storage, 404, requests, weight and layout shift."""
import re

import pytest

from conftest import HOME, MISSING, PARTS, WORK

BACKGROUND = "getComputedStyle(document.body).backgroundColor"
WHITE, INK = "rgb(255, 255, 255)", "rgb(21, 21, 46)"
PAGES = [HOME, WORK, MISSING]


@pytest.mark.parametrize("system, before, after", [("light", WHITE, INK), ("dark", INK, WHITE)])
@pytest.mark.parametrize("start", [HOME, WORK])
def test_theme_follows_system_then_choice_on_every_page(open_page, site, start, system, before, after):
    page = open_page(start, color_scheme=system)
    toggle = page.get_by_role("button", name="Dark theme")
    assert page.evaluate(BACKGROUND) == before
    toggle.click()
    for path in [start, *PAGES]:
        page.goto(site + path)
        assert page.evaluate(BACKGROUND) == after, path
        assert toggle.get_attribute("aria-pressed") == str(after == INK).lower(), path
    assert page.evaluate("Object.keys(localStorage)") == ["theme"]


@pytest.mark.parametrize("path", PAGES)
def test_stored_theme_is_set_before_the_page_shows(open_page, path):
    """The choice must be on <html> before <body> exists, or the wrong theme flashes."""
    page = open_page(path, color_scheme="light")
    page.evaluate("localStorage.setItem('theme', 'dark')")
    page.add_init_script("""new MutationObserver((_, watcher) => {
        if (!document.body) return;
        window.themeAtBody = document.documentElement.dataset.theme;
        watcher.disconnect();
    }).observe(document, { childList: true, subtree: true })""")
    page.reload()
    assert page.evaluate("window.themeAtBody") == "dark"


def test_works_when_storage_is_blocked(open_page):
    page = open_page(WORK)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.add_init_script(
        "Object.defineProperty(window, 'localStorage', { get() { throw new DOMException('', 'SecurityError') } })")
    page.reload()
    page.get_by_role("button", name="Dark theme").click()
    assert page.evaluate(BACKGROUND) == INK
    page.locator(PARTS).first.get_by_role("link", name="Next").click()
    page.locator(PARTS).nth(1).wait_for(state="visible")
    assert errors == []


@pytest.mark.parametrize("path", [HOME, WORK])
def test_reads_in_full_without_javascript(open_page, path):
    page = open_page(path, java_script_enabled=False)
    assert page.locator("button:visible, input:visible").count() == 0, "a control that does nothing"
    if path == WORK:
        parts = page.locator(PARTS)
        assert [part.is_visible() for part in parts.all()] == [True] * 5
        assert parts.get_by_role("link", name=re.compile("^(Back|Next)$")).count() == 0, "Back or Next shows"
        last = parts.last.get_attribute("id")
        page.locator(f'nav a[href="#{last}"]').click()
        assert page.url.endswith("#" + last)
    summaries = page.locator("main details:not([open]) > summary")
    count = summaries.count()
    assert count > 0
    for _ in range(count):
        summaries.first.click()
    assert summaries.count() == 0


@pytest.mark.parametrize("path", [HOME, WORK])
def test_nothing_moves(open_page, path):
    page = open_page(path, reduced_motion="no-preference")
    assert page.evaluate("document.getAnimations().length") == 0
    assert page.evaluate("getComputedStyle(document.documentElement).scrollBehavior") == "auto"


def test_404_at_a_nested_address(open_page, site):
    page = open_page()
    response = page.goto(site + "a/missing/page")
    assert response.status == 404
    assert "noindex" in page.locator("meta[name=robots]").get_attribute("content")
    assert "not found" in page.locator("main").inner_text().lower()
    links = page.locator("main a").evaluate_all("links => links.map(link => link.href)")
    assert site in links and site + WORK in links
    page.locator("main a").first.click()
    page.wait_for_url(site)


@pytest.mark.parametrize("path", PAGES)
def test_no_third_party_requests_and_light_load(open_page, site, path):
    page = open_page(path)
    responses = []
    page.on("response", lambda response: responses.append(response))
    page.reload(wait_until="networkidle")
    assert [r.url for r in responses if not r.url.startswith((site, "data:"))] == []
    sizes = {r.url: len(page.request.get(r.url).body()) for r in responses if r.url.startswith(site)}
    assert sum(sizes.values()) <= 300_000
    assert sum(size for url, size in sizes.items() if url.endswith(".js")) <= 25_000


@pytest.mark.parametrize("path", PAGES)
def test_console_is_clean(open_page, site, path):
    page = open_page(path)
    messages = []
    page.on("console", lambda message: messages.append(f"{message.text[:90]} {message.location.get('url', '')}"))
    page.on("pageerror", lambda error: messages.append(str(error)))
    page.reload(wait_until="networkidle")
    # The browser itself reports the 404 status of the missing address. That is expected.
    assert [m for m in messages if not (path == MISSING and "404" in m and MISSING in m)] == []


@pytest.mark.parametrize("path", [HOME, WORK])
def test_layout_does_not_shift(open_page, engine, path):
    if engine != "chromium":
        pytest.skip("only Chromium reports layout shift")
    page = open_page(path, width=375, height=812)
    page.reload(wait_until="networkidle")
    shift = page.evaluate("""() => new Promise(done => {
        let total = 0;
        new PerformanceObserver(list => list.getEntries().forEach(entry => total += entry.value))
            .observe({ type: 'layout-shift', buffered: true });
        setTimeout(() => done(total), 500);
    })""")
    assert shift <= 0.1
