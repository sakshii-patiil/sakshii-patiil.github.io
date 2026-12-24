"""Run with: python -m unittest discover -s scripts/tests"""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).parents[1] / "release_go.py"
GO = {"go": True, "date": "2026-12-31", "decision": "D30"}


class ReleaseGo(unittest.TestCase):
    def answer(self, content):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "release.json"
            if content is not None:
                path.write_text(content, encoding="utf-8")
            result = subprocess.run([sys.executable, str(SCRIPT), str(path)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.strip()

    def test_a_complete_go_publishes(self):
        self.assertEqual(self.answer(json.dumps(GO)), "go=true")
        self.assertEqual(self.answer(json.dumps({**GO, "decision": 30})), "go=true")

    def test_anything_else_skips_publishing_without_failing(self):
        without = [{key: GO[key] for key in GO if key != missing} for missing in GO]
        wrong = [{**GO, "go": False}, {**GO, "go": "true"}, {**GO, "go": 1}, {**GO, "date": "soon"},
                 {**GO, "decision": "yes"}, {**GO, "decision": True}, [], "go", None]
        for content in [None, "", "{", *map(json.dumps, without + wrong)]:
            with self.subTest(content=content):
                self.assertEqual(self.answer(content), "go=false")


if __name__ == "__main__":
    unittest.main()
