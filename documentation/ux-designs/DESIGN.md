# Design: Sakshi Patil portfolio

**Status: round 2, owner answered "great work" on 2026-12-24, build started**

Version 2, 2026-12-24. Covers R4 and R5, and the design side of R6, R7, R8, R11, R15 and R16. Copy and case data come from `../pm-decisions/PLAN.md` version 3; if they differ, the plan wins.

**Change note, 2026-12-24 (round 2).** The owner liked mockup 1 and asked for more depth: one critical bug end to end, stronger reporting and documentation, and AI in testing. The booking form, jar, bites and large ladybird are gone. The page now opens on a critical login bug, with nine case stages, a full report and an AI section. Palette, fonts and flat shapes stay. Round 1 is kept in `mockups/round-1/`.

**Change note, 2026-12-24 (after the first QA audit).** This document now describes the site in `docs/`. Changed for the bugs in the [audit](../qa-audits/2026-12-24-bugs.json); the fixes await QA's retest.

| Bug | Design change |
|---|---|
| BUG-01 | The sample-case label stays under the header through the case. The hero ticket has a "Sample case" tag |
| BUG-02 | The stage list and "In my work" scroll with the page |
| BUG-03 | The stage 2 outcome waits for an answer |
| BUG-06, BUG-08 | Radios are drawn in CSS and show the outline on every focus |
| BUG-07 | Links in paragraphs are at least 24px high |
| BUG-11 | Print rules added |
| BUG-12 | Font note corrected |

## Mockups

The pictures are the round 2 mockups and have not been changed since. **Where they differ from the site or this document, the site and this document are newer.**

| Picture | Shows |
|---|---|
| [first-screen-desktop.png](mockups/first-screen-desktop.png), [first-screen-mobile.png](mockups/first-screen-mobile.png) | 1440x900 and 375x812, at 2x |
| [desktop-light.png](mockups/desktop-light.png), [desktop-dark.png](mockups/desktop-dark.png), [mobile-light.png](mockups/mobile-light.png) | Full page, case open at stage 6 |
| [case-stages.png](mockups/case-stages.png), [case-stages-mobile.png](mockups/case-stages-mobile.png) | All nine stages, 1440 and 375. Also the no-JavaScript layout, except the controls (see section 7) |
| [decision-states.png](mockups/decision-states.png) | Decision states |
| [404.png](mockups/404.png) | Page not found |

Sources: `mockups/home.html` and `mockups/404.html`. They are static, and their CSS holds the exact values below. Fonts in the pictures were loaded from Google Fonts at render time only. The files point to `docs/assets/fonts/`, which now holds the same families.

## 1. The idea: three layers disagree

The page says locked. The API signs in. The database holds a lock and a new session. That contradiction is the main picture, and it returns until it is solved.

| Where | Form |
|---|---|
| Hero | Three lanes meet one lock line. Only the API lane breaks through |
| Stages 5, 6, 7 | Layer strip fills in as evidence arrives |
| Report | Same strip, as evidence |
| Stage 9 | All three cells blue: the layers agree |
| 404 | Two lanes, Link and Site, disagree |

Colour has a job. Ink and white do most of the work. **Coral** is critical or failed. **Yellow** is attention or a decision. **Blue** is verified, passed or actionable. State is always in words too.

No terminal hero, alarm effects, dashboards, charts, shadows, gradients, pills or icon rows. Corners are square, except 4px on buttons.

## 2. Assets

In `assets/`. Inline them; they are decorative (`aria-hidden="true"`, `focusable="false"`).

| File | Use |
|---|---|
| `bug.svg` | 48x48 mark. Head and legs use `currentColor`, wings #ff6a57. Never put it on coral |
| `favicon.svg` | Mark on yellow, fixed colours |
| `social.html` | Source for `docs/assets/social.png`. Render at 1200x630, scale 1, after `document.fonts.ready` |

The mark appears only in the hero (42px; 32px under 768), beside "The check that caught it" in stage 6 (28px), on the 404 page and as the favicon.

Social image alt text: "Sakshi Patil, QA automation engineer. Sample case: a critical login bug, release on hold. Page locked, API signed in, database has a new session."

## 3. Colour tokens

Light is the `:root` default. Dark applies with `prefers-color-scheme: dark` when no choice is stored, or with `data-theme="dark"`. `data-theme="light"` overrides a dark system. Set `color-scheme` to match.

| Token | Light | Dark | Use |
|---|---|---|---|
| `--bg` | #ffffff | #15152e | Page, header, stage |
| `--band` | #eef0fb | #20224a | Case section, code, ticket header, flow steps, menu panel |
| `--text` | #15152e | #f4f5ff | Text |
| `--muted` | #4a4c6e | #b9bddf | Dates, places, "Not checked yet" |
| `--rule` | #15152e | #c9d1ff | 3px rules, evidence border, lock line, current stage |
| `--line` | #6f7296 | #8388b5 | 2px dividers, dashed cells |
| `--link` | #2f4bff | #aeb9ff | Links, bullets, Pass, radio accent |
| `--act` / `--act-t` | #2f4bff / #ffffff | #aeb9ff / #15152e | Primary button |
| `--act-h` | #1f35c9 | #d3d9ff | Primary button hover |
| `--focus` | #2f4bff | #ffcf24 | Focus outline |
| `--mark` / `--mark-t` | #ffe58a / #15152e | #ffcf24 / #15152e | Highlighted code |

Fixed in both themes: `--blue:#2f4bff` with white text; `--coral:#ff6a57` and `--yellow:#ffcf24` with `--ink:#15152e` text. On the Contact block set `--act:#fff; --act-t:#15152e; --act-h:#dfe4ff; --focus:#fff`. `theme-color`: #ffffff light, #15152e dark.

### Contrast (calculated with the WCAG 2.x formula)

| Foreground | Light `--bg` | Light `--band` | Dark `--bg` | Dark `--band` | Needs |
|---|---|---|---|---|---|
| `--text` | 17.82 | 15.69 | 16.42 | 13.93 | 4.5 |
| `--muted` | 8.23 | 7.25 | 9.68 | 8.21 | 4.5 |
| `--link` | 5.88 | 5.18 | 9.49 | 8.05 | 4.5 |
| `--line` | 4.64 | 4.09 | 5.22 | 4.43 | 3 |
| `--rule` | 17.82 | 15.69 | 11.92 | 10.11 | 3 |
| `--focus` | 5.88 | 5.18 | 12.05 | 10.22 | 3 |

| Pair | Ratio | Needs |
|---|---|---|
| White on blue (cells, tags, light button, Contact and its focus) | 5.88 | 4.5 |
| Ink on coral | 6.32 | 4.5 |
| Ink on yellow | 12.05 | 4.5 |
| Ink on #ffe58a (light highlight) | 14.28 | 4.5 |
| White on #1f35c9 (light hover) | 8.71 | 4.5 |
| Ink on #aeb9ff (dark button) / on #d3d9ff (hover) | 9.49 / 12.84 | 4.5 |
| Ink on #dfe4ff (Contact button hover) | 14.15 | 4.5 |
| Current stage text on `--rule`, light / dark | 17.82 / 11.92 | 4.5 |

Never use coral (2.82) or yellow (1.48) as text on white. Blue cells on the dark page are 3.03 against it; their white text carries the meaning.

## 4. Type

Self-hosted in `docs/assets/fonts/`, Latin subset (U+0020-007E, U+00A0-00FF, U+2013-2014, U+2018-201D, U+2022, U+2026), woff2, `font-display: swap`, with the SIL OFL 1.1 licence file (`OFL.txt`). The tick and cross (U+2713, U+2715) fall back to a system font.

| Family | Weight | File | Size measured |
|---|---|---|---|
| Red Hat Display | 900 | `red-hat-display-900.woff2` | 14KB |
| Red Hat Text | variable, use 500 and 700 | `red-hat-text-var.woff2` | 30KB |
| Red Hat Mono | 500 | `red-hat-mono-500.woff2` | 10KB |

Preload Display and Text only. Fallbacks: `"Arial Black", Arial, sans-serif`; `system-ui, sans-serif`; `ui-monospace, Consolas, monospace`.

| Style | Font | Size | Line height | Tracking |
|---|---|---|---|---|
| h1 | Display 900 | `clamp(4rem, 23vw, 11.5rem)`; from 1024px `min(14.4vw, 13rem)`, one line | .88 | .015em |
| h2 | Display 900 | `clamp(2.25rem, 1.7rem + 2.4vw, 3.75rem)` | 1.02 | 0 |
| h3 | Display 900 | `clamp(1.5rem, 1.3rem + .8vw, 2rem)` | 1.15 | .01em |
| h4, legends | Display 900 | 1.25rem | 1.25 | .02em |
| Result figure | Display 900 | `clamp(2rem, 1.5rem + 2vw, 3.25rem)` | 1.05 | 0 |
| Verdict word | Display 900 | 1.75rem | 1.1 | .02em |
| Rank numeral | Display 900 | `clamp(6rem, 14vw, 11rem)` | .8 | 0 |
| Role | Text 700 | `clamp(1.25rem, 1rem + .8vw, 1.625rem)`; from 1024px 1.875rem | 1.3; 1.25 | 0 |
| Lead | Text 500 | `clamp(1.0625rem, 1rem + .3vw, 1.25rem)`; from 1024px 1.5rem | 1.5; 1.45 | 0 |
| Story and bug title (`.quote`) | Text 700 | `clamp(1.375rem, 1.2rem + .8vw, 1.875rem)` | 1.35 | 0 |
| Body | Text 500 | 1.0625rem | 1.65 | 0 |
| Label sentence, nav | Text 500, 700 | .9375rem | 1.5 | 0 |
| Inline code / code block | Mono 500 | 1rem / .9375rem | 1.65 / 1.6 | 0 |

`text-wrap: balance` on headings, role and label; `pretty` on other text. Do not tighten tracking, or letters touch. Text measure is at most 62 to 64ch. The "Decision" tag is .875rem; nothing else is below .9375rem. Keep DEMO-101 and DEMO-117 unbroken with `white-space: nowrap`.

## 5. Spacing and grid

- Container `min(100% - 40px, 1200px)`; from 768px `min(100% - 80px, 1200px)`.
- Section padding 72px top and bottom; 112px from 1024px. A `--bg` section after another `--bg` section has 0 top padding.
- h2 to content 40px. Blocks inside a stage 32px apart.
- Breakpoints: 360 and 480 (small tables and strips), 768, 1024. Below 1024 sections are one column in source order.
- `html { scroll-padding-top: 104px }`, for the header and the case label. Grid children get `min-width: 0`.

## 6. Components

**Buttons.** Min height 48px, padding 0 24px, 2px border, radius 4px, Text 700. Primary: `--act`. Secondary: no fill, `currentColor` border; hover adds a 2px underline. Active: `translateY(1px)`.
**Text link or text button.** Underlined 2px, offset .2em, 10px vertical padding when alone. Hover: 3px. Links inside paragraphs are `display: inline-block`, so the target is as tall as its line and at least 24px.
**Focus.** `outline: 3px solid var(--focus); outline-offset: 3px`, everywhere. Use `:focus-visible`, but plain `:focus` on radios, because WebKit drops `:focus-visible` after an arrow key.
**Sticky items.** The header and the case label. From 1024px the short job headings in Experience also stick; they hold nothing focusable. Do not make a column with links or buttons sticky: it can be taller than the window and hide focus.
**Skip link.** Off screen until focused, then a primary button fixed at 12px, 12px.
**Header.** 64px, sticky, `--bg`. Name (Display, 1.25rem, .02em), nav, theme toggle. From 1024px nine links, 20px apart, 44px high: Results, Experience, Case file, Reporting, AI, Projects, Robotics, Skills, Contact. Below 1024px a `<details>` "Menu"; its panel is absolute, full width, `top:64px`, `--band`, padding 16px 20px 24px, two columns, 48px rows, `max-height: calc(100svh - 64px)`, scrollable. It works without JavaScript; script closes it on link click and on Escape, returning focus to the summary. Expose only one nav at a time.
**Theme toggle.** 44x44px, name "Dark theme", `aria-pressed`, half-filled circle, 24px, rotated 180deg when on. Hidden until script runs.
**Tag.** Padding 4px 10px, Text 700, 1rem, square. Coral, yellow or blue. Outlined: no fill, 2px `--line` border, or 2px `--ink` on yellow, with 2px vertical padding.
**Evidence frame.** 3px `--rule` border, yellow header with a 3px bottom rule, then content. Used by the hero panel and the report.
**Ticket.** 2px `--line` border; header row on `--band` with id, type and priority; body padding 20px.
**Layer strip.** Three equal cells, 3px gap, padding 10px 14px: layer name, then state in 700. Blue, coral, or dashed 2px `--line` with "Not checked yet". Under 480px the cells become three rows, name left (6rem), state right.
**Table.** Real `<table>` with caption and header cells. 3px `--rule` under the head, 2px `--line` between rows. "✓ Pass" in `--link`, "✕ Fail" in `--text`, both 700. The critical row is coral. Under 768px each row is a block with a 3px top rule: row header first, then label and value pairs (7.25rem and the rest) from `data-l`. Under 360px labels sit above values. Setting `display:block` removes table semantics in some browsers, so add `role="table"`, `row`, `cell`, `columnheader` and `rowheader` explicitly, and hide the head visually, not with `display:none`.
**Code block.** `--band`, 20px padding, scrolls inside itself, `tabindex="0"`, `role="region"` and a label. The line that matters is in `<mark>`. Output follows directly on coral.

**Verdict.** The word is the largest thing in the row, in a 9.5rem left column (above the text under 768px).

| Verdict | Word | Draft text |
|---|---|---|
| Keep | White on blue block | Unchanged |
| Change | Ink on yellow block | Changed phrase highlighted, then an added line starting "+": "at the API and in the database too" |
| Reject | Outlined, 3px `--rule` | Struck through with `<del>` |

Reason in body text below. Use `<ins>` for the added line.

**Decision.** `<fieldset>` with the question as legend. Options are rows with 2px `--line` between them, a 24px radio, label 700. The radio is a native input with `appearance: none`: a 2px `--line` ring; when checked, a `--link` ring and a 12px `--link` dot. Forced colours restore the browser's own radio. The result appears under its own option.

## 7. Sections

"375" applies up to 1023px unless noted; "1440" from 1024px.

### Hero (`top`)
- **1440:** padding 24px top, 88px bottom. Name across the full container on one line. Below, 32px: columns 5fr 7fr, 64px gap. Left: role, lead, actions (LinkedIn primary, GitHub secondary, "Open the case file" to `#case`). Right: evidence.
- **375:** name on two lines, role, lead, actions, evidence. The panel's header shows on a 375x812 first screen.
- **Evidence header:** DEMO-117, Critical tag, outlined "Sample case" tag, "Release on hold", bug title. On narrow screens the row wraps, and the tag still shows on the 375x812 first screen.
- **Lanes:** a label (112px), a track (96px), a result. The lock line is 8px `--rule` at the end of the track, headed "Account locked, 14:02:10". The Page and Database tracks are 8px `--line` and stop at it. The API track is 24px coral, passes through a gap in the line and joins its cell. Under 768px the track is 44px and the label sits above the result.
- **Cells:** Page "Locked, Shows the locked message"; API "Signed in, 200 and a session"; Database "Locked, is_locked is true" and "New session, 9001, at 14:05:32".
- The made-up label closes the panel. Tracks and mark are `aria-hidden`; the words carry everything.

### Results (`results`)
Four columns from 768px, two below. Each has a 3px top rule, a figure, one bold line, and the employer in `--muted`. No bars: 55% has no defined baseline.

| Figure | Line | Employer |
|---|---|---|
| 31% | Fewer post-release trade settlement defects | State Street |
| 2 hours | Full regression, down from multiple days | EdPlus at Arizona State University |
| 55% | More automated regression coverage across core clinical modules | Deloitte |
| 35% | More efficient test creation and script maintenance, with an AI testing agent | EdPlus at Arizona State University |

### Experience (`experience`)
Three rows, 3px top rule, padding 32px 0 48px. At 1440: 4fr 8fr, 64px gap, left column sticky at 96px. Left: employer h3, title 700, place and dates muted. Right: domain line (700, 1.1875rem), then four bullets, 12px apart, critical work first. Bold only the metric phrase.

### Case file (`case`)
Section on `--band`. h2 "Case file: the lock that only the page obeys", then the label in `--text`.
- **Label:** sticky at `top: 64px` on `--band`, 4px vertical padding, while any part of the case is in view. From 1024px the whole sentence sticks. Below that only "Sample case." sticks, in 700, and the rest scrolls away.
- **1440:** 272px stage list, 32px gap, stage panel on `--bg` with 48px padding (20px at 375, 40px at 768). The list scrolls with the page: number, name, and a yellow "Decision" tag on 2 and 8. Rows are 48px, full-width buttons. The current row is filled `--rule` with `--bg` text and `aria-current="step"`. "Start over" sits below.
- **375:** a 48px bar on `--rule`, "Stage 6 of 9: API checks" and "All stages". It is a button with `aria-expanded` that opens the same list in flow below it; choosing a stage closes it.
- **Foot of a stage:** Back (secondary) and "Next: [stage name]" (primary), above a 2px line. Under 480px only "Next" shows; the stage name stays for screen readers. No Back on stage 1, no Next on 9.

| Stage | Layout | Strip |
|---|---|---|
| 1 User story and Jira ticket | Ticket. The story is large; four numbered criteria | none |
| 2 What the story does not say | Intro: "The criteria are clear. The risk is in what they leave out." Decision 1. After an answer, the outcome with an 8px yellow left edge: count reset and criterion 5. Then "Also open" | none |
| 3 Test plan | 7fr 5fr: ranked risks with numbered tags (coral, yellow, outlined) beside exit and not covered. Three verdicts full width | none |
| 4 Test data | Table of four accounts, password note, one Reject | none |
| 5 Exploratory testing | Charter. Two columns: session notes; network panel with the missing `POST /api/login` in yellow. Next question in Display, 1.375rem | Locked, not checked, not checked |
| 6 REST Assured API checks | Results table with Cora's row in coral, then the Java check and its output | Locked, Signed in, not checked |
| 7 Database validation | SQL with the join condition highlighted, one returned row with tagged times, expected and actual, conclusion | Locked, Signed in, Locked with a new session |
| 8 Reporting | Bug ticket, decision 2, link to the full report | none |
| 9 Automation | Build 41 and 42 table, reason, then the release call as a blue tag beside "Still open" | Locked; Refused, 403; Locked, no new session |

**States**

| State | What shows |
|---|---|
| Load | Stage 1, no choice made, no results, no stage 2 outcome |
| Nothing selected, then checked | "Choose an answer first." in 700 above the buttons. Focus stays |
| Other choice, checked | Its result under that option. No red, no score |
| Best choice, checked | Its result, opening with a tag: "Biggest risk" (blue) or "My call" (yellow) |
| Show the answer | All three results; the selection does not change |
| New choice after a result | Old result clears until checked again. In stage 2 the outcome hides too |
| Outcome in stage 2 | Appears with the first result, from either button and for any choice, right or not. "Also open" is always visible |
| Start over | Choices, results and the stage 2 outcome clear, stage 1, focus on its heading |
| Stage change | Focus moves to the stage heading (`tabindex="-1"`) |
| No JavaScript | All stages stacked, 24px apart, with every result and the stage 2 outcome shown. Radios become a plain list. Stage list, bar, Back, Next, Check, Show and Start over are absent |

Announce the empty-check message and results through a polite live region.

### Reporting and documentation (`reporting`)
At 1440: 8fr 4fr, 64px gap. **Left:** the report in an evidence frame. Header: DEMO-117, "Linked to DEMO-101", title. Then the label, then a `<dl>` with 10rem terms and 2px lines: severity, impact, steps, expected, actual, evidence (strip), root cause, fix, verification, release decision ("Hold build 41" yellow, "Go for build 42" blue), open risk, prevention. Terms sit above values under 768px. **Right:** "In my work", scrolling with the page, five short plain-text items, no boxes. Below the report at 375.

### AI in testing (`ai`)
**Flow:** ordered list of five steps, 3px gaps, on `--band`. "I review" is yellow, 2.2 times as wide, 2rem Display, with "against the requirement: keep, change or reject". From 1024px a 150px high row; below that a stack. **Then** a 2x2 grid of text: At EdPlus, AI-Assisted Test Case Generation, Code, This site. **Last,** under a 3px rule, in h3 style: "AI suggestions can be wrong, so none is accepted without review."

### Projects and code (`projects`)
Two projects, 7fr 5fr, no boxes. Then h3 "More code on GitHub" and three rows: repository link (Mono), description, language; 4fr 7fr 2fr at 1440, stacked at 375.

### Robotics (`robotics`)
4fr 8fr at 1440. "All India Rank" above the numeral 5; right: role h3, dates, two paragraphs, secondary button "Watch my intro film". Credit the rank to the team.

### Skills and education (`background`)
`<dl>` in two columns at 1440, 11rem terms; one column at 375 with terms above. Then degrees and certifications, 7fr 5fr. No bars or badges.

### Contact (`contact`) and footer
Full-width blue, white text: h2 "Hiring for QA automation? Send me a message.", the "I break software on purpose" line, LinkedIn (white button), GitHub (outlined). Footer on `--bg`: name and "Back to top".

### 404
No header. "Page not found" as h1, `clamp(3.25rem, 10vw, 8rem)`. "The link and the site disagree. The address may be wrong, or the page may have moved." Primary button to `/`. Two lanes: Link "Page is here, What the address says"; Site "404, No page at this address". Inline CSS and SVG, root-absolute font paths, system theme or stored choice, no toggle.

## 8. Widths and zoom

- **320:** as 375, with table labels above values. LinkedIn and GitHub share a row.
- **768:** one column with the menu; tables are tables again, evidence lanes use the wide form, results are four across.
- **200% zoom** of a 1440px window behaves as 720px.
- The mockup has no page overflow at 320, 375, 768, 1024, 1200 or 1440, in step view and with all stages open. Do not hide a problem with `overflow-x:hidden`.

## 9. Motion

| What | Normal | Reduced motion |
|---|---|---|
| API track, once on load | Grows from the left through the lock line, 600ms, 300ms delay, `cubic-bezier(.2,.8,.2,1)` | None; final state |
| Stage or result appears | Opacity 0 to 1, 160ms | Instant |
| Hover, toggle | 120ms | Instant |
| Anchor scroll | Smooth | `scroll-behavior:auto` |

Nothing loops and text never waits for motion. Put it all inside `@media (prefers-reduced-motion: no-preference)`. In forced-colours mode give tags, strip cells and evidence cells a 1px border.

## 10. Print

- Always light colours, with block colours kept (`print-color-adjust: exact`).
- All nine stages, every decision result and the stage 2 outcome, 24px apart, as without JavaScript.
- Hidden: navigation, menu, theme toggle, skip link, stage list, Back, Next, radios, messages and decision buttons. The name stays.
- Nothing is sticky or animated. Code wraps.
- Avoid breaks after headings and captions, and inside tickets, verdicts, strips, options, report rows and table rows.

## 11. Choices made where the plan was silent

1. The case heading, "The check that caught it", "All three layers now agree." and the 404 lines are new microcopy, not claims.
2. The case opens at stage 1. The full-page pictures show stage 6, its busiest stage.
3. The stage 2 outcome was always visible in round 2. It now waits for an answer, because it gave the answer away (BUG-03).
4. The changed AI draft shows my edit as an added line. The reason stays word for word.
5. Java and SQL are wrapped onto shorter lines than in the plan; the code is the same.
