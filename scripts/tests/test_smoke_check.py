"""Run with: python -m unittest discover -s scripts/tests"""

import sys
import tempfile
import threading
import unittest
from contextlib import redirect_stdout
from http.server import BaseHTTPRequestHandler, HTTPServer
from io import StringIO
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
import smoke_check  # noqa: E402


class SmokeCheck(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.folder = Path(self.temporary.name)
        (self.folder / "css").mkdir()
        for name in ("index.html", "404.html", "css/site.css", ".nojekyll"):
            (self.folder / name).write_text(name)
        live = self.live = {"/": b"index.html", "/index.html": b"index.html",
                            "/404.html": b"404.html", "/css/site.css": b"css/site.css"}

        class Site(BaseHTTPRequestHandler):
            def do_GET(self):
                body = live.get(self.path.split("?")[0])
                self.send_response(200 if body else 404)
                self.end_headers()
                self.wfile.write(body or b"404.html")

            def log_message(self, *_):
                pass

        self.server = HTTPServer(("127.0.0.1", 0), Site)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.site = f"http://127.0.0.1:{self.server.server_port}/"

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.temporary.cleanup()

    def check(self):
        with redirect_stdout(StringIO()) as output:
            code = smoke_check.main([self.site, "--folder", str(self.folder), "--attempts", "2", "--wait", "0"])
        return code, output.getvalue()

    def test_a_matching_site_passes(self):
        self.assertEqual(self.check()[0], 0)

    def test_an_old_file_fails(self):
        self.live["/css/site.css"] = b"old"
        code, output = self.check()
        self.assertEqual(code, 1)
        self.assertIn("css/site.css: differs", output)

    def test_a_missing_file_fails(self):
        del self.live["/css/site.css"]
        self.assertIn("css/site.css: HTTP 404", self.check()[1])

    def test_a_missing_address_must_answer_404(self):
        self.live["/no/such/page"] = b"404.html"
        self.assertIn("missing page: HTTP 200", self.check()[1])


if __name__ == "__main__":
    unittest.main()
