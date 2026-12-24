"""Shared setup: a local copy of the site, three browsers, and a page factory."""
import functools
import http.server
import threading
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
ENGINES = ["chromium", "firefox", "webkit"]


def pytest_addoption(parser):
    parser.addoption("--site", help="Test this address instead of the local docs/ folder")
    parser.addoption("--engine", action="append", choices=ENGINES, help="Browser to use. Default: all three")


def pytest_generate_tests(metafunc):
    if "engine" in metafunc.fixturenames:
        engines = metafunc.config.getoption("engine") or ENGINES
        # One worker per browser, so each browser starts only once.
        params = [pytest.param(name, marks=pytest.mark.xdist_group(name)) for name in engines]
        metafunc.parametrize("engine", params, scope="session")


class PagesHandler(http.server.SimpleHTTPRequestHandler):
    """Serves docs/ and, like GitHub Pages, answers a missing address with 404.html."""

    def send_error(self, code, message=None, explain=None):
        if code != 404:
            return super().send_error(code, message, explain)
        body = (DOCS / "404.html").read_bytes()
        self.send_response(404)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


@pytest.fixture(scope="session")
def site(request):
    """Address of the site under test, ending in a slash."""
    address = request.config.getoption("site")
    if address:
        yield address.rstrip("/") + "/"
        return
    handler = functools.partial(PagesHandler, directory=str(DOCS))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}/"
    server.shutdown()


@pytest.fixture(scope="session")
def browser(engine):
    with sync_playwright() as playwright:
        browser = getattr(playwright, engine).launch()
        yield browser
        browser.close()


@pytest.fixture
def open_page(browser, site):
    """Returns open_page(path, width, height, **context options)."""
    contexts = []

    def open_page(path="", width=1440, height=900, **options):
        options.setdefault("reduced_motion", "reduce")
        context = browser.new_context(viewport={"width": width, "height": height}, **options)
        contexts.append(context)
        page = context.new_page()
        page.goto(site + path)
        return page

    yield open_page
    for context in contexts:
        context.close()


def go_to_stage(page, number):
    """Opens a case stage at any width, including when the stage list is folded."""
    page.locator("#stage-list button").nth(number - 1).evaluate("button => button.click()")
