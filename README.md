# Sakshi Patil: QA automation portfolio

The source of my portfolio site. It shows my work as a QA automation engineer, and a made-up login bug followed from user story to release decision.

**Live site:** https://sakshii-patiil.github.io/

## How it is made

I direct four AI agents as the owner. I set the goals, choose the direction and approve the design.

| Agent | Work |
|---|---|
| PM | Plan, decisions and release call |
| UI | Design and mockups |
| Dev | Site, scripts and workflows |
| QA | Tests, audits and retests |

Their instructions are in [`.claude/agents`](.claude/agents/), and the facts they may use are in [`team/BRIEF.md`](team/BRIEF.md).

## Folders

| Folder | Contents |
|---|---|
| [`docs`](docs/) | The website: plain HTML, CSS and JavaScript, with no build step |
| [`documentation`](documentation/) | Plan, design, dev logs, QA audits and daily updates |
| [`tests`](tests/) | Site tests, in pytest and Playwright |
| [`scripts`](scripts/) | Daily update, release check and live site check, with unit tests |
| [`.github/workflows`](.github/workflows/) | Checks and publishes the site, and writes the daily update at 9:07 PM New York time |
| [`.github/agents`](.github/agents/) | Public agent profiles for GitHub's Agents tab |

## Run the site

You need Python 3. Then open http://localhost:8000/.

```
python -m http.server 8000 --directory docs
```

## Run the tests

```
pip install pytest pytest-xdist playwright
python -m playwright install
python -m pytest tests -n 3 --dist loadgroup
python -m unittest discover -s scripts/tests
```

More options are in [`tests/README.md`](tests/README.md). The site is published only when these tests pass on `main` and the PM has recorded a go in `documentation/pm-decisions/release.json`.

The Red Hat fonts are used under the [SIL Open Font License](docs/assets/fonts/OFL.txt).
