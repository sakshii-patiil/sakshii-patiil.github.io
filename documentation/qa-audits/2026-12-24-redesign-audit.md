# QA audit of the redesign, 2026-12-24

Full round on the new site in `docs/`: `index.html`, `see-me-work.html` and `404.html`. Written by the QA agent. The test cases are in [TEST-CASES.md](TEST-CASES.md). The audit of the first version is [2026-12-24-audit.md](2026-12-24-audit.md).

**Result: no open bugs. QA recommends release.** The round found BUG-16 and BUG-17, and the owner found BUG-15. All three are fixed and retested, and BUG-13 from the first version is closed. The bugs are also in [2026-12-24-redesign-bugs.json](2026-12-24-redesign-bugs.json).

## How it was tested

- Playwright 1.58 on Windows, in Chromium, Firefox and WebKit, against a local server. The files in `docs/` did not change during or after the final run.
- **Final run, with the publishing workflow's own test command:** 394 tests, 378 passed, 0 failed, 16 skipped, in 4 minutes. The skips are checks that need only one browser.
- Just before that, the same files also passed in six parts at the same time, two for each browser, with no failure.
- The run before the fixes had one cause of failure, BUG-16: three tests, in each of the three browsers.
- The 40 script tests passed.
- By hand or by one-off script: the brief, screenshots in both themes, PDFs, external addresses, 200% text and quick reloads.

## Bugs

| Id | Severity | Title | Status |
|---|---|---|---|
| BUG-15 | S3 | Two links at the end of "See me work" opened different places on the home page. Found by the owner | Closed |
| BUG-16 | S3 | The EdPlus entry on the home page is not the approved version | Closed |
| BUG-17 | S4 | WebKit: a very quick reload of a part link stays at the top | Closed |
| BUG-13 | S3 | Firefox: a focused item can be partly covered | Closed |

### BUG-15. Two links at the end of "See me work" opened different places

- **Steps:** On "See me work", click "See my results" in the closing, then go back and click "Back to home" in the footer.
- **Expected:** Links that go home land in the same place.
- **Actual:** "See my results" landed halfway down the home page, and "Back to home" at the top.
- **Fix:** The closing button is now "Back to home", and the footer has "Back to top".
- **Retest:** Pass in three browsers. "Back to home" and the name in the header open the top of the home page. A new test clicks every internal link on both pages at 1440 and 375px, and each lands on the right page and section.

### BUG-16. The EdPlus entry on the home page is not the approved version

- **Steps:** Open the home page and read the EdPlus entry in Experience.
- **Expected:** As in [the approved copy](../ux-designs/round-4-content.md) and D34: two sentences and the link "Read the full story", which opens `see-me-work.html`. The technical details appear only on that page.
- **Actual:** There is no link. A "Technical details" expander repeats four points that are also on the "See me work" page. The facts in it are correct.
- **Fix:** The link replaces the expander.
- **Retest:** Pass in three browsers. The words match the approved copy, and the link opens the "See me work" page.

### BUG-17. WebKit: a very quick reload of a part link stays at the top

- **Steps:** In WebKit at 1366x625, open `see-me-work.html#part-4` and reload at once.
- **Expected:** The page shows part 4.
- **Actual:** 4 of 4 tries stayed at the top of the page. Part 4 was open and focused, but below the screen. With half a second before the reload, 4 of 4 tries worked. At 375x812, and in Chromium and Firefox, it always worked.
- **Why S4:** People rarely reload that fast, and one scroll or click fixes it. Not checked in Safari itself.
- **Fix:** `parts.js` goes to the part once more, just after the page has loaded.
- **Retest:** Pass. 16 of 16 reloads in each browser, half of them at once, at two window sizes. A new automated test covers it.

## Results by requirement

| Requirement | Result | Evidence |
|---|---|---|
| R1 Accuracy | Pass | Both pages read against the brief. Every number is on the approved list. 88% and "Not to scale" appear nowhere |
| R2 Completeness | Pass | Every approved sentence is there, in order. The home page is under 480 visible words |
| R3 Links | Pass | All internal links land correctly. Seven GitHub addresses and the film answered 200. LinkedIn blocks automated requests, so the button was clicked in a real browser on 2026-12-26, and it opened the right profile |
| R4, R5 Design | Pass, by eye | Compared with DESIGN.md. "See me work" looks like every other menu item, on desktop and phone |
| R6 Responsive | Pass | 320, 375, 768, 1024 and 1440px, 720x450, 320x256, every part, and everything open. 200% text at 1440 and 375px |
| R7 Themes | Pass | Follows the system, and the choice carries across all three pages |
| R8 Contrast | Pass | All text at least 4.5:1 and focus outlines at least 3:1, in both themes |
| R9 Keyboard and focus | Pass | BUG-13 no longer happens in Firefox, forwards or backwards, at 1366x625 and 375x812 |
| R10, R12 Parts | Pass | List, Back, Next, part links, browser Back and reload |
| R11 Motion | Pass | No animation or smooth scrolling |
| R13 Performance | Pass, Lighthouse not run | Within 300KB per page and 25KB of script. Layout shift at most 0.1. Clean console |
| R14 Privacy | Pass | No phone, email or local path in the public files. No third-party request |
| R15, R16 Search, 404 | Pass | Metadata, sitemap and social image. The 404 page works at a nested address |
| R17 No JavaScript | Pass | All five parts show, with no dead control |
| R18 Hosting | Pass | Relative paths, no build step |
| R20 Documents | Not tested in this round | Links and privacy only |
| R21 Workflows | Partly tested | The check job's test commands pass on Windows, and the release step answers "go". They also pass on GitHub, which published the site. The evening schedule has run twice, about 6.5 hours late each time. A pull request run has not been seen yet |
| Print | Pass | Both pages, from the dark theme: light colours, all parts and details, no menu or Back and Next |
| Login case removed | Pass | No trace in the pages, styles, scripts or sitemap. `login-bug.html` answers 404 |

## Gaps from the mock review

| Gap | Result |
|---|---|
| GAP-D06 Jargon labels | Closed. None is left |
| GAP-D10 Toolkit and closing | Closed. Approved by the owner (D35) |
| GAP-U01 Two looks on one site | Built as proposed: square panels and yellow buttons here, rounded cards and blue buttons on the home page, with a shared header, footer, fonts and themes. Approved by the owner (D35) |
| GAP-U02 Header | Closed. Same header on one line. The current page is marked in the code only, as the owner asked later |
| GAP-U03 Dark theme and phone layout | Closed. Cards stack, and the list becomes a "Part 1 of 5" bar |
| GAP-U04 Control states | Closed. The answers are gone. Only the open part is yellow in the list, and focus shows on every control |
| GAP-U05 Colours | Closed. One yellow for the main buttons. The coral cards left with the login case |
| GAP-U06 Text sizes | Closed. All five part titles and takeaways share one size each |
| GAP-U08 How the parts work | Closed |

## Not tested

- A real phone, Safari itself and a screen reader. The steps are in [manual-check-script.md](manual-check-script.md)
- Lighthouse, and zoom in a real browser

## Live site, 2026-12-24

- **Published:** GitHub run 51692773724. The check, the publishing and the live site check all passed.
- **First try:** Run 51691882142 stopped before publishing, with 377 passed and 1 failed: the label test, in Firefox at 768px. The overlap could not be reproduced on the page. The test now reads both positions in one call, checks more scroll positions, and still fails when the label is made to overlap. See the dev log.
- **Files:** All 17 files answer and match `docs/`.
- **By script in Chromium, Firefox and WebKit:** the menu, Next and "Back to home" work, with no console error and no third-party request.
- **Phones, 2026-12-26:** the live site was tapped through as an emulated iPhone 15, iPhone SE and Pixel 7: menu, all five parts, and back home. No sideways scroll or error, and every button is at least 44px high.
- **Still to do by a person:** test on a real phone and with a screen reader.
