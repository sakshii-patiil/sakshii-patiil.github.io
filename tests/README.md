# Site tests

Repeatable checks for the portfolio site, written with pytest and Playwright for Python. The requirement numbers and the latest results are in [the audits](../documentation/qa-audits/). The same checks in plain words, with the manual ones, are in [the test cases](../documentation/qa-audits/TEST-CASES.md).

They cover both pages, `index.html` and `see-me-work.html`, and `404.html`.

| File | Covers |
|---|---|
| `test_content.py` | The approved words in order, facts, every number, page length, nothing left of the old login case, labels, links, metadata, and private details anywhere in this repository |
| `test_work_page.py` | The five parts and their links, the label that stays in view, and print |
| `test_accessibility.py` | Keyboard, visible focus, structure, contrast, target size |
| `test_layout.py` | 320 to 1440px wide, and 200% and 400% zoom |
| `test_resilience.py` | Themes across pages, blocked storage, no JavaScript, 404, requests, weight, console |

The words are compared with [the approved copy](../documentation/ux-designs/round-4-content.md), and the toolkit with `team/BRIEF.md`. If the copy changes, change that file and the page together.

## Run

```
pip install pytest pytest-xdist playwright
python -m playwright install
python -m pytest tests -n 3
```

This runs one worker for each browser. The tests start and stop their own copy of `docs/`. Useful options:

- `--site https://sakshii-patiil.github.io/` tests the live site.
- `--engine chromium` uses one browser. Without it, tests run in Chromium, Firefox and WebKit.

A failing test means an open bug, not a broken test. Known failures are listed in the latest audit.
