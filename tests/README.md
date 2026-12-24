# Site tests

Repeatable checks for the portfolio site, written with pytest and Playwright for Python. The requirement numbers and the latest results are in [the audits](../documentation/qa-audits/). The same checks in plain words, with the manual ones, are in [the test cases](../documentation/qa-audits/TEST-CASES.md).

| File | Covers |
|---|---|
| `test_content.py` | Facts, sample-case labels, links, metadata, and private details anywhere in this repository |
| `test_case_file.py` | The nine stages, both decisions, and values that must agree |
| `test_accessibility.py` | Keyboard, visible focus, structure, text contrast, target size |
| `test_layout.py` | 320 to 1440px wide, and 200% zoom |
| `test_resilience.py` | Themes, blocked storage, no JavaScript, 404, requests, weight, console |

## Run

```
pip install pytest pytest-xdist playwright
python -m playwright install
python -m pytest tests -n 3
```

This runs one worker for each browser. The tests start and stop their own copy of `docs/`. Useful options:

- `--site https://sakshii-patiil.github.io/` tests the live site.
- `--engine chromium` uses one browser. Without it, tests run in Chromium, Firefox and WebKit.

A failing test means an open bug, not a broken test. Known failures are listed in the latest audit. These tests do not replace a screen reader, a real phone or Safari.
