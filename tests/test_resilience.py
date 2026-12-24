"""Themes, missing scripts, blocked storage, 404, requests, weight and layout shift."""
import pytest

BACKGROUND = "getComputedStyle(document.body).backgroundColor"
WHITE, INK = "rgb(255, 255, 255)", "rgb(21, 21, 46)"


@pytest.mark.parametrize("system, before, after", [("light", WHITE, INK), ("dark", INK, WHITE)])
def test_theme_follows_system_then_choice(open_page, site, system, before, after):
    page = open_page(color_scheme=system)
    toggle = page.get_by_role("button", name="Dark theme")
    assert page.evaluate(BACKGROUND) == before
    toggle.click()
    page.reload()
    assert page.evaluate(BACKGROUND) == after
    assert toggle.get_attribute("aria-pressed") == str(after == INK).lower()
    assert page.evaluate("Object.keys(localStorage)") == ["theme"]
    page.goto(site + "missing/page")
    assert page.evaluate(BACKGROUND) == after


def test_works_when_storage_is_blocked(open_page):
    page = open_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.add_init_script(
        "Object.defineProperty(window, 'localStorage', { get() { throw new DOMException('', 'SecurityError') } })")
    page.reload()
    page.get_by_role("button", name="Dark theme").click()
    assert page.evaluate(BACKGROUND) == INK
    page.locator(".stage:visible .next").click()
    assert errors == []


def test_reads_in_full_without_javascript(open_page):
    page = open_page(java_script_enabled=False)
    assert page.locator(".stage:visible").count() == 9
    assert page.locator(".option-result:visible").count() == 6
    assert page.locator("button:visible, input:visible").count() == 0


def test_reduced_motion(open_page):
    page = open_page(reduced_motion="reduce")
    assert page.evaluate("document.getAnimations().length") == 0
    assert page.evaluate("getComputedStyle(document.documentElement).scrollBehavior") == "auto"


def test_404_at_a_nested_address(open_page, site):
    page = open_page()
    response = page.goto(site + "a/missing/page")
    assert response.status == 404
    assert page.locator("meta[name=robots]").get_attribute("content") == "noindex"
    assert page.get_by_role("heading", level=1).inner_text() == "Page not found"
    page.get_by_role("link", name="Go to the home page").click()
    assert page.url == site


def test_no_third_party_requests_and_light_load(open_page, site):
    page = open_page()
    responses = []
    page.on("response", lambda response: responses.append(response))
    page.reload(wait_until="networkidle")
    assert [r.url for r in responses if not r.url.startswith(site)] == []
    sizes = {r.url: len(page.request.get(r.url).body()) for r in responses}
    assert sum(sizes.values()) <= 300_000
    assert sum(size for url, size in sizes.items() if url.endswith(".js")) <= 25_000


def test_console_is_clean(open_page):
    page = open_page()
    messages = []
    page.on("console", lambda message: messages.append(f"{message.text[:90]} {message.location.get('url', '')}"))
    page.on("pageerror", lambda error: messages.append(str(error)))
    page.reload(wait_until="networkidle")
    assert messages == []


def test_layout_does_not_shift(open_page, engine):
    if engine != "chromium":
        pytest.skip("only Chromium reports layout shift")
    page = open_page(width=375, height=812)
    page.reload(wait_until="networkidle")
    shift = page.evaluate("""() => new Promise(done => {
        let total = 0;
        new PerformanceObserver(list => list.getEntries().forEach(entry => total += entry.value))
            .observe({ type: 'layout-shift', buffered: true });
        setTimeout(() => done(total), 500);
    })""")
    assert shift <= 0.1
