# Design: Sakshi Patil portfolio

**Status: round 5, ready to build. The owner sees the built version before it goes live.**

Version 5, 2026-12-24. The owner's Figma design sets the home page and the shared parts. The owner's later mock sets the "See me test" page. This document turns both into exact values for plain HTML and CSS. The words are in [round-4-content.md](round-4-content.md); text in `[brackets]` here is a placeholder. The decisions are D32 and D33 in [DECISIONS.md](../pm-decisions/DECISIONS.md).

**The rule for the build:** someone holding the owner's design beside the built page should see the same design. Section 2 lists every intended difference from Figma, and [the gap list](2026-12-24-mock-review-design.json) those from the mock. Anything else that differs is a bug.

Two pages, `index.html` (home) and `login-bug.html` ("See me test"), plus `404.html`.

## 1. History

| Round | What it was | Outcome |
|---|---|---|
| 1 | Bold flat illustration with a ladybird. Files: [mockups/round-1](mockups/round-1/) | The owner liked the look and asked for a more experienced feel |
| 2 | One page opening on a critical login bug, with nine case stages. Pictures: [desktop](mockups/desktop-light.png), [mobile](mockups/mobile-light.png) | Built and released. The owner then found it too heavy on QA for other readers |
| 3 | A short home page and a separate case page. Files: [home](mockups/round-3/home.html), [case](mockups/round-3/case.html) | Not built. Replaced by round 4 |
| 4 | The owner's Figma design | Stays for the home page and the shared parts |
| 5 | The owner's mock of the "See me test" page | This document, sections 5.11 to 5.17 and 6.2 |

The values of rounds 1 to 3 no longer apply, nor does the round 4 layout of the "See me test" page.

## 2. Differences from the Figma design

### Fixes

| # | In the design | In the build | Reason |
|---|---|---|---|
| 1 | LinkedIn and GitHub are disabled in Contact. LinkedIn in the hero and the case footer jumps to Contact | Real links everywhere. The "not yet available" line goes | Contact is the purpose of the site |
| 2 | The theme switch is on the home page only, and the choice is lost between pages | The same switch on both pages. The choice is stored and used by all three pages | The theme should not change between pages |
| 3 | The case page stays light on a dark system | It has the dark theme, from the same tokens | Same reason |
| 4 | Fonts load from Google | Fonts load from `assets/fonts/` | No request to another company |
| 5 | "Multiple days" and "2 hours" are bars, the second at 22% | Two rows with an icon tile each, in the same card and the same two colours (5.8) | The starting time is not known exactly, so any bar length is invented |
| 6 | The focus outline uses the text colour of the control. On filled buttons that is white on white, or navy on navy (1.0:1) | The outline is always `--ink`, and `--accent-ink` in the hero | Keyboard users could not see the focus |
| 7 | Only section links leave room for the sticky banner | The whole page does, with `scroll-padding-top` | The banner could cover a focused item |
| 8 | The banner is always sticky | It scrolls with the page when the window is 400px high or less | At high zoom it would take a third of the window |
| 9 | No print rules | Section 9 | Closed details and dark colours print badly |

### Changes that come from the content

| In the design | In the build |
|---|---|
| Menu item "How I work" | "See me test", highlighted the same way, with a stronger look on its own page (5.2) |
| The layout of the case page | Replaced by the mock (6.2) |
| The banner covers the whole page | It covers the case only (5.15) |

### Additions

Things the content needs and the design does not show: a facts row (5.10), a resume slot (5.4), the 404 page (6.3), and the favicon and social image (section 10).

### Kept on purpose

- **Tight headings.** At -.045em, some letters in the largest headings touch, such as "ft" in "software". This is the design's look, so it stays. If the owner wants it looser, change the two heading tracking values only.
- **14px small text.** It passes contrast in both themes.
- **The moon icon** in both themes.

## 3. Tokens

### Colour

| Token | Light | Dark | Used for |
|---|---|---|---|
| `--paper` | `#ffffff` | `#15152e` | Page, cards on a panel |
| `--panel` | `#eef0fb` | `#20224a` | Alternate sections, tags, icon buttons |
| `--ink` | `#15152e` | `#f4f5ff` | Headings, main text, focus outline |
| `--muted` | `#4a4c6e` | `#b9bddf` | Longer text, dates, captions |
| `--line` | `#c8cbea` | `#565987` | Rules and card borders. Decorative only |
| `--accent` | `#ffcf24` | `#2f4bff` | Hero background |
| `--accent-ink` | `#15152e` | `#ffffff` | Text, artwork and focus outline in the hero |
| `--highlight` | `#ffe58a` | `#ffcf24` | Made-up case only: banner, closing band, label |
| `--note` | `#fff4cc` | `#3d3723` | Callouts, Keep, Change and answer tags. Text is `--ink` |
| `--alert-soft` | `#ffe4df` | `#4d2a3c` | The stage 5 clue and Cora's row. Text is `--ink` |
| `--link` | `#2f4bff` | `#aeb9ff` | Links, filled buttons, result figures, stage numbers |
| `--link-ink` | `#ffffff` | `#15152e` | Text on `--link` |

The same in both themes:

| Token | Value | Used for |
|---|---|---|
| `--navy` | `#15152e` | Text on yellow, highlight and coral. Hero tile |
| `--yellow` | `#ffcf24` | Logo tile, "2 hours" tile. On "See me test": filled buttons, current stage, selected answer, state cards. Always with `--navy` text |
| `--coral` | `#ff6a57` | Critical and fail. Background only, never text |

Set the light values on `:root`. Set the dark values under `@media (prefers-color-scheme: dark)` on `:root:not([data-theme="light"])`, and again on `:root[data-theme="dark"]`. Set `color-scheme` to match. The design uses `light-dark()`; the block form gives the same colours and also works in older browsers.

### Contrast

Calculated with the WCAG 2.x formula. Text needs 4.5:1. Controls, icons and focus outlines need 3:1.

| Pair | Light | Dark |
|---|---|---|
| `--ink` on `--paper` / `--panel` | 17.8 / 15.7 | 16.4 / 13.9 |
| `--muted` on `--paper` / `--panel` | 8.2 / 7.3 | 9.7 / 8.2 |
| `--link` on `--paper` / `--panel` | 5.9 / 5.2 | 9.5 / 8.1 |
| `--link-ink` on `--link` | 5.9 | 9.5 |
| `--accent-ink` on `--accent`, also the hero focus outline | 12.1 | 5.9 |
| `--link` button shape on `--accent` | 4.0 | 3.1 |
| `--navy` on `--highlight` | 14.3 | 12.1 |
| `--navy` on `--coral` | 6.3 | 6.3 |
| `--navy` on `--yellow` | 12.1 | 12.1 |
| `--ink` on `--note` / `--alert-soft` | 16.0 / 14.8 | 10.9 / 11.3 |
| `--yellow` on `--paper` | 1.5 | 12.1 |
| `--line` on `--paper` / `--panel` | 1.6 / 1.4 | 2.7 / 2.3 |

Text in the hero is never `--link`: on yellow it is only 4.0:1. `--line` never carries meaning alone. In the light theme the yellow shape is faint on white, so yellow is never the only sign: the current stage and the selected answer are also bold, and the answer has a check and an `--ink` border.

### Space, corners and width

| Item | Value |
|---|---|
| Container | `width: calc(100% - 40px)`, `max-width: 1120px`, centred. From 1024px: `calc(100% - 80px)` |
| Section padding, top and bottom | 56px. From 1024px: 96px |
| Results padding | 40px. From 768px: 48px |
| Grid | 12 columns, 32px gap |
| Corners | 4px small focusable text, 6px tags, tiles and icon buttons, 8px buttons and small cards, 12px cards, 16px the "See me test" card and the hero tile |
| Corners on "See me test" | 0 for cards, callouts, rows, code and tags, as in the mock. Buttons 8px. The header and footer do not change |
| Borders | 1px |
| Shadows | Hero tile: `6px 6px 0 #15152e42`. Open mobile menu: `0 10px 15px -3px rgb(0 0 0 / .1), 0 4px 6px -4px rgb(0 0 0 / .1)`. No others |

Breakpoints, all `min-width`: 640, 768 and 1024px.

## 4. Type

Red Hat Display for headings, Red Hat Text for everything else, Red Hat Mono for small lines, stage numbers and code. Fallbacks: `system-ui, sans-serif` and `monospace`. Turn on font smoothing (`-webkit-font-smoothing: antialiased; -moz-osx-font-smoothing: grayscale`).

| Style | Font and weight | Size / line height | From 768px | Tracking |
|---|---|---|---|---|
| Title, `h1` | Display 900 | 40px / 1.01 | 64px / 1.01 | -.045em |
| Heading, `h2` | Display 900 | 28px / 1.08 | 40px / 1.08 | -.035em |
| Result figure | Display 900 | 36px / 1 | 48px / 1 | -.025em |
| Item title, `h3` | Display 800 | 20px / 28px | same | 0 |
| Skill group, `h3` | Display 800 | 18px / 28px | same | 0 |
| Site name | Text 700 | 18px / 28px | same | -.025em |
| State card value | Text 700 | 20px / 28px | same | 0 |
| Stage title, `h3` | Display 900 | 28px / 1.08 | 40px / 1.08 | -.035em |
| Takeaway | Text 700 | 20px / 28px | 22px / 30px | 0 |
| Callout | Text 700 | 20px / 28px | same | 0 |
| Label (cards, tags, "Stage 1 of 9") | Text 700, uppercase | 14px / 20px | same | .08em |
| Body | Text 400 | 16px / 1.5 | 18px / 1.5 | 0 |
| Report text | Text 400 | 16px / 1.625 | 18px / 1.625 | 0 |
| Technical details | Text 400 | 16px / 1.625 | same | 0 |
| Button | Text 700 | 16px / 24px | same | 0 |
| Small | Text 400 or 700 | 14px / 20px | same | 0 |
| Small line (eyebrow) | Mono 700, uppercase | 14px / 20px | same | .12em |
| Code block | Mono 500 | 14px / 22px | same | 0 |

- Write small lines in normal case in the HTML, and use `text-transform` for the capitals.
- The design asks for Text 800 and 900 in two places. That family stops at 700, so 700 is what the design shows.
- Use `rem` in the CSS (16px = 1rem), so text follows the browser's text size.
- Keep "re-test" on one line inside headings with `white-space: nowrap`.

### Font files

| Needed | In `assets/fonts/` |
|---|---|
| Display 900 | Yes |
| Text 400, 600, 700 | Yes, one variable file for 400 to 700 |
| Mono 500, for code | Yes |
| **Display 800**, for item titles | **No** |
| **Mono 700**, for small lines and stage numbers | **No** |

Two files need adding, from the same open-licensed families. Adding them needs the owner's permission. Until then, use Display 900 for item titles and the browser's own bold of Mono 500. Both look slightly different from the design. The hosted files have no arrow character, so arrows are always SVG icons.

## 5. Components

### 5.1 Icons

24x24 `viewBox`, no fill, `stroke="currentColor"`, `stroke-width="1.7"`, round caps and joins, `aria-hidden="true"`.

| Icon | Content |
|---|---|
| bug | `<rect x="7" y="8" width="10" height="12" rx="5"/><path d="M9 8V6a3 3 0 0 1 6 0v2M12 12v8M3 9l4 2m10 0 4-2M3 15h4m10 0h4M4 21l4-3m8 0 4 3"/>` |
| arrow | `<path d="M4 12h15m-6-6 6 6-6 6"/>` |
| diagonal | `<path d="M6 18 18 6M8 6h10v10"/>` |
| moon | `<path d="M20 15a8.8 8.8 0 0 1-11-11 8.8 8.8 0 1 0 11 11Z"/>` |
| lock | `<rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3m-4 5v2"/>` |
| alert | `<path d="m12 3 10 17H2L12 3Zm0 6v5"/><path d="M12 17h.01"/>` |
| plus | `<path d="M5 12h14M12 5v14"/>` |
| menu | `<path d="M4 7h16M4 12h16M4 17h16"/>` |
| check | `<path d="m5 12 4 4L19 6"/>` |
| calendar (added) | `<rect x="4" y="5" width="16" height="16" rx="2"/><path d="M8 3v4M16 3v4M4 11h16"/>` |
| clock (added) | `<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>` |
| search (mock) | `<circle cx="11" cy="11" r="7"/><path d="m16 16 5 5"/>` |
| server (mock) | `<rect x="3" y="4" width="18" height="7" rx="1.5"/><rect x="3" y="13" width="18" height="7" rx="1.5"/><path d="M7 7.5h.01M7 16.5h.01"/>` |
| shield (mock) | `<path d="M12 3 4 6v5c0 5 3.4 8.4 8 10 4.6-1.6 8-5 8-10V6l-8-3Z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>` |
| user (mock) | `<circle cx="10" cy="8" r="4"/><path d="M3 20c.5-4 3.4-6 7-6m4 4 2.5 2.5L21 16"/>` |
| note (mock) | `<path d="M4 4h16v10l-6 6H4V4Z"/><path d="M14 20v-6h6"/>` |
| download (added, for the resume slot) | `<path d="M12 4v11m-5-5 5 5 5-5M5 20h14"/>` |

### 5.2 Header

- `--paper`, 1px `--line` below, content at least 72px high, space between, 12px gap. Not sticky.
- **Name:** 32px yellow tile (6px corners) with a 20px navy bug, 10px gap, then the name. At least 44px high, links home.
- **Links, from 1024px:** 4px apart. Each is 14px bold, `--ink`, 8px side padding, at least 44px high, 6px corners.
- **Theme switch:** a 44px square, `--panel`, 1px `--line`, 6px corners, 18px moon. 16px from the links, 8px below 640px.
- **Menu, below 1024px:** `<details>` with a summary that looks like the theme switch, a 20px menu icon and the hidden word "Menu". The panel is absolute under the header, full width, `--paper`, line above and below, 12px by 20px padding, links 4px apart, with the shadow from section 3.

**"See me test"** stands out in both menus, with a 16px bug 6px before the words:

| Where | Look |
|---|---|
| On the home page and 404 page | `--panel` background, `--link` text, as in the design |
| On its own page | `--link` background, `--link-ink` text, and `aria-current="page"` |

### 5.3 Theme switch behaviour

A `<button type="button" aria-pressed>` with the name from the content file. It is `hidden` in the HTML, and the script shows it. The stored choice (`light` or `dark`) becomes `data-theme` on `<html>` before first paint, on all three pages. Without a stored choice, the system setting applies. The current `js/theme.js` already works this way.

### 5.4 Buttons

At least 48px high, 20px by 10px padding, 8px corners, 16px bold, 8px gap to a 16px icon. Rows wrap with 12px gaps.

| Kind | Look |
|---|---|
| Filled | `--link` with `--link-ink` |
| Filled, in the content of "See me test" | `--yellow` with `--navy`. One style for the opening button, Next and the closing button |
| Outlined | Transparent, 1px border and text in the current colour. In Contact the colour is `--link` |

LinkedIn has the diagonal icon in the hero, and none in Contact, as in the design. On "See me test" it has the icon in the closing.

**Resume slot (not decided).** Outlined, with the download icon, between LinkedIn and "See my work" in the hero, and last in the Contact row. Leave an HTML comment in both places and show nothing. The three hero buttons fit on one line at 1440px and stack at 320px.

### 5.5 Links and expanders

- **Text link:** `--link`, bold, underline on hover, at least 44px high when it stands alone. Inside a paragraph or list it is always underlined, with a line at least 24px high.
- **Technical details, and every expander on "See me test":** `<details>`, 12px above. Summary: inline, at least 44px high, 14px bold, 16px plus icon, 8px gap, dotted underline 4px below the text. The plus turns 45 degrees when open. The browser's own marker is hidden. Content: `max-width: 65ch`, 2px `--line` on the left, 16px left padding, 16px text in `--muted`.
- **Lists inside it:** discs, 20px left padding, 8px between items. A bold lead-in is `--ink`. A sub-heading is 16px bold in `--ink`, 16px above.

### 5.6 Hero artwork

From 768px, at most 328px square, centred in its columns, hidden from screen readers. Strokes use the hero text colour.

```html
<svg viewBox="0 0 328 328" fill="none">
  <defs><pattern id="hero-grid" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="currentColor" opacity=".38"/></pattern></defs>
  <rect x="4" y="4" width="320" height="320" fill="url(#hero-grid)"/>
  <path d="M16 40V16h24m248 0h24v24m0 248v24h-24m-248 0H16v-24" stroke="currentColor" stroke-width="2"/>
  <path d="M164 10v308M10 164h308" stroke="currentColor" opacity=".34"/>
  <circle cx="164" cy="164" r="126" stroke="currentColor" stroke-dasharray="3 6"/>
  <circle cx="164" cy="164" r="101" stroke="currentColor" opacity=".65"/>
  <circle cx="164" cy="164" r="71" stroke="currentColor" opacity=".65"/>
  <g fill="currentColor"><circle cx="164" cy="63" r="5"/><circle cx="265" cy="164" r="5"/><circle cx="164" cy="265" r="5"/><circle cx="63" cy="164" r="5"/></g>
</svg>
```

In the centre: an 84px navy tile, 16px corners, the shadow from section 3, and a 32px bug in `#f4f5ff`. The tile is the same in both themes.

### 5.7 Results

A list with a line above and below. Below 768px: one column, 20px above and below each item, lines between. From 768px: three equal columns, 20px by 24px padding, vertical lines between, no left padding on the first. Each item: figure in `--link`; 8px; text at weight 600, at most 34ch; 8px; source, 14px `--muted`.

### 5.8 Re-test card (changed)

The design's card: `--paper`, 1px `--line`, 12px corners, 24px padding (32px from 768px), centred vertically beside the text. A small line in `--muted`, then 24px.

Inside, an ordered list of two rows, 20px apart. Each row: a 52px tile, 8px corners, 28px icon, 16px gap, then the value in Display 900, 28px / 32px, -.025em.

| Row | Tile | Icon |
|---|---|---|
| Multiple days | `--link` with `--link-ink` | calendar |
| 2 hours | `--yellow` with `--navy` | clock |

No bars, axis or percentage. "Not to scale" follows, 20px below, 14px `--muted`.

### 5.9 Tags

| Tag | Look |
|---|---|
| Skill | `--panel`, `--ink`, 6px by 12px padding, 14px bold, 6px corners, 8px apart. On a panel: `--paper` |
| Sample label | The same size, `--highlight` with `--navy` |

Tags are not links and have no hover state.

### 5.10 Facts row (added)

For education and certifications. It copies the design's Robotics line: 24px above, 1px `--line`, 24px, then `<strong>` in `--ink` followed by text in `--muted`. Two paragraphs, 12px apart, under the skill groups. The link to the toolkit follows, 12px below, with an arrow icon.

### 5.11 Questions (stages 2 and 8)

The question is a paragraph with an `id`. Under it, a `<ul aria-labelledby>` of choices, 12px apart. Each item holds the choice and, directly below it, its reason.

- **Choice:** a `<button type="button" aria-pressed>`, full width, at least 56px high, 14px by 18px padding, 1px `--ink` border, 16px / 24px text aligned left. First a 22px ring (2px, current colour), then 14px, then the words.
- **Reason:** 14px by 18px padding, `--panel`, 6px `--ink` line on the left. "Correct" or "My call" is a `--note` tag before the text.

| State | Look |
|---|---|
| Not chosen (all, at first) | `--paper`, `--ink`. Empty ring, no reason, no tag |
| Hover | `--panel` |
| Chosen | `--yellow` with `--navy`, bold, a check in the ring, reason shown |
| Another one chosen | The first returns to "not chosen" and its reason hides |

Choosing never marks the other choices, so visitors can try each one. Every reason sits in its own `aria-live="polite"` container, so it is read out when it appears.

**Without JavaScript,** the HTML has each choice as bold text in the same box, without a ring, and all reasons visible. The script swaps the boxes for buttons and hides the reasons.

### 5.12 Stage workspace

**HTML.** A `<nav>` labelled by its heading "Investigation stages" (an `h2`, Text 700, 20px / 28px), then nine `<section class="stage" id="stage-1" aria-labelledby>` in order. The nav holds a `<details open>` with an ordered list of links to `#stage-1` to `#stage-9`. These are links, not tabs, so no arrow keys and no `tablist`.

**Layout.** From 1024px: list 3 columns, one empty, stage 8. The list is sticky, 64px from the top, at most `calc(100vh - 80px)` high, and scrolls inside if needed. Below 1024px: one column, 32px apart.

| Part | Look |
|---|---|
| List link | At least 44px high, 10px by 16px padding, 16px / 24px, no underline. Hover: `--panel` |
| Current stage | `--yellow` with `--navy`, bold, `aria-current="step"` |
| List summary | Hidden from 1024px. Below that, a 48px `--yellow` bar with "Stage 1 of 9" in bold and a 20px plus. The list is closed at first and closes after a choice |

**Each stage, in this order:**

1. `h3`: "Stage 1: User story and Jira ticket", with `tabindex="-1"`. All nine use the same size.
2. The takeaway, 16px below, at most 44ch. In stage 5 and stage 7 the takeaway is the callout.
3. One piece of evidence, 24px below (table).
4. One expander, 16px below (5.5). Closed at first.
5. A row, 32px below: "Stage 1 of 9" as an outlined tag on the left; Back (outlined) and Next (filled) on the right, 12px apart. It wraps on a phone. No Back on stage 1, no Next on stage 9.

| Stage | Evidence |
|---|---|
| 1 | Note callout: ticket line, then the story in bold. The story is also the takeaway |
| 2 | Question (5.11) |
| 3 | A line of text, then three verdict cards |
| 4, 6, 9 | Table (5.14). In stage 6, Cora's row is `--alert-soft` and bold |
| 5 | Alert callout, then the table of two calls |
| 7 | Timeline, then a note callout with the takeaway |
| 8 | "Release or hold?" in the takeaway style, the question (5.11), then the link to the report |

**Script.** One stage shows; the others get `hidden`. Back and Next are links to the neighbouring stage. They are `hidden` in the HTML, and the script shows them.

- **The address decides.** On load and on `hashchange`, the script finds the element named in the hash. If it is a stage, or is inside one, that stage opens. An empty hash opens stage 1. Any other hash, such as `#report`, leaves the open stage alone; on load it still opens stage 1. So links to one stage, reload, and the browser's Back button all work.
- **After a move,** the stage scrolls to the top and its `h3` gets focus, without an outline. A screen reader then reads the new title. On a first load without a hash, nothing scrolls and nothing takes focus.
- **A link to the stage that is already open** does not fire `hashchange`, so run the same step on click.
- Answers stay as they were when the visitor leaves a stage and returns.

**Without JavaScript,** all nine stages show in order, 72px apart, and the list stays open.

### 5.13 Callouts, verdicts, timeline and code

- **Callout:** 20px padding (24px from 640px), a 20px icon, 16px gap, text in the callout style. Note: `--note`, with the note icon in stage 1 and the alert icon in stage 7. Alert: `--alert-soft` with the alert icon. No other pink or red.
- **Verdict cards:** a list, one under the other, 12px apart. `--panel`, 20px padding. The verdict as a tag, 8px, the AI draft in bold, 8px, the reason in `--muted`. Keep and Change have `--note` tags. Reject has an outlined tag.
- **Tag on this page:** 4px by 10px padding, label style.
- **Timeline:** an `<ol>` of two. Each has a 44px `--panel` tile with a 1px `--muted` border and a 22px icon (lock, user), a bold 18px title and a `<time>` in `--muted`. A 2px `--muted` line joins the tiles: across from 640px, down on a phone. It is not to scale and shows no duration.
- **Java, SQL and error text:** `--panel`, 1px `--line`, 16px padding, 12px above, code style in `--ink`. No syntax colours. Long lines scroll inside the block, which has `tabindex="0"`, `role="region"` and an `aria-label`.
- **Inline code:** Mono 500 at .9em, no background, breaks when needed.

### 5.14 Tables

No frame. 16px / 24px, 10px by 12px cell padding, aligned left and top, a 1px `--line` under each row, header in bold.

- **Below 640px,** each row becomes a block with 12px padding, and the column name (bold, 6.5rem wide) stands beside each value. The header row is visually hidden. Changing `display` removes table meaning in some browsers, so set the ARIA table roles in the HTML.
- **Pass** is plain text. **Fail** is a coral tag in normal case. The word is always there.

### 5.15 Case frame

The made-up case must never be taken for real work, and the real toolkit must never be taken for part of the case. One wrapper, `case`, holds everything from the label to the end of the bug report:

1. **It opens with the label:** an `<aside>` with an `aria-label`, `--highlight` with `--navy`, 14px bold, 8px padding, 16px alert icon, 8px gap, 1px `#15152e40` line below. From 640px it is sticky at the top. Because it is inside the wrapper, it stops where the case ends.
2. **Below 640px** the full label scrolls away and the short one stays. The short one is the next element in the wrapper: the same look, 37px high, sticky, `aria-hidden="true"`, and pulled up 37px so it waits behind the full label (`z-index` 3 and 4).
3. **It closes with a band:** full width, 12px high, `--highlight`, decorative.
4. In a window 400px high or less, nothing is sticky and the short label is hidden.

### 5.16 Toolkit (added)

Directly after the closing band, on `--paper`, standard section padding.

- **Real label:** a tag with a 16px check icon, `--link` with `--link-ink`, 14px bold, with the content file's small line in normal case. It answers the yellow label with a different colour and icon.
- 16px, `h2`, 24px, then the ten groups in the style of the home page's skill groups: one column, two from 640px, three from 1024px, 24px apart. A long tag may wrap.

### 5.17 Closing (added)

`--panel`, standard section padding. `h2`, 16px, one line of text, 24px, then LinkedIn (filled) and "See my work" (outlined).

## 6. Pages

### 6.1 Home

| Section | Background | Layout |
|---|---|---|
| Hero | `--accent` | From 768px: text 7 columns, artwork 5, centred. Small line with a 24px by 1px dash before it, 16px, `h1` (at most 18ch), 24px, text (at most 44ch), 32px, buttons |
| Results | `--paper` | Small line in `--muted` as the `h2`, 20px, list |
| Featured work, `work` | `--panel` | From 1024px: text 7 columns, card 5. Small line in `--link`, 16px, `h2` (at most 23ch), 24px, three paragraphs 12px apart (at most 65ch) with leads in `--ink`, Technical details |
| Experience, `experience` | `--paper` | `h2`, 24px, a list with lines above, below and between, 24px padding each. From 768px: job 5 columns, text 7. Name, 4px, role (14px bold), 4px, dates (14px `--muted`) |
| See me test, `see-me-test` | `--paper`, no top padding | A `--panel` card, 16px corners, 24px padding (40px from 768px). From 768px: text 8 columns, label and button 4, stacked and aligned right, 16px apart. Small line in `--link` with a 20px bug |
| Projects, `projects` | `--panel` | Three cards, 16px apart, one column below 768px: `--paper`, 1px `--line`, 12px corners, 24px padding. Then one Technical details for all three, then the Robotics line in the facts row style |
| Skills, `skills` | `--paper` | Four groups, 24px apart: one column, two from 640px, four from 1024px. Title, 12px, tags. Then the facts row and the toolkit link |
| Contact, `contact` | `--panel` | `h2` (at most 26ch), 24px, buttons |
| Footer | `--paper`, line above | 16px padding, 14px `--muted`, wraps. Link on the right |

### 6.2 See me test

Sections alternate between `--paper` and `--panel`. The background does not change from stage to stage, because the open stage changes in place.

| Part | Background | Layout |
|---|---|---|
| Header | `--paper` | The same header as the home page (5.2), on one line |
| Opening | `--paper` | Small line in `--link`, 16px, `h1`, 32px, three cards, 32px, filled button to `#case`, 12px, one small line in `--muted` |
| Opening cards | | A list. One column with 12px gaps, three from 768px with 24px gaps. `--panel`, 24px padding, a 36px icon (search, server, shield), 16px, then text with a bold lead |
| Case label, `case` | `--highlight` | 5.15 |
| Case header | `--panel` | `h2`, 16px, one line in `--muted` with the severity and "Build 41 on hold" in bold `--ink`, 32px, three state cards |
| State cards | | A `<dl>`. One column with 12px gaps, three from 768px with 24px gaps. 20px padding: label with a 20px icon, 8px, value, 4px, one line of text. Page and Database: `--yellow`, lock icon. API: `--coral`, alert icon. All with `--navy` |
| Investigation stages | `--paper` | 5.12 |
| Full bug report, `report` | `--panel` | Small line in `--muted`, 12px, `h2`, 24px, a `<dl>` with lines between rows and 12px padding. From 640px: a 10rem label column and a 16px gap. Steps are a numbered list. Then the expander, with rows in the same style |
| Closing band | `--highlight` | 5.15 |
| Toolkit, `toolkit` | `--paper` | 5.16 |
| Closing | `--panel` | 5.17 |
| Footer | `--paper`, line above | As on the home page. "Back to top" on the right. "Back to home" is the second button in the closing |

`html { scroll-padding-top: 64px }` on this page.

### 6.3 404 (added)

The header, then the hero filling the rest of the window: small line `[404]`, `h1` `[heading]`, one line of text, a filled button to the home page and an outlined one to "See me test". The artwork stays from 768px. GitHub Pages serves this file at any depth, so styles are inline and paths start with `/`.

## 7. States and access

| State | Rule |
|---|---|
| Hover | Buttons and links: underline. Theme switch: `--ink` border. Stage link and answer: `--panel` background |
| Focus | `outline: 2px solid var(--ink); outline-offset: 2px` on `:focus-visible`. In the hero and on the 404 page's hero: `--accent-ink` |
| Skip link | Hidden until focused, then fixed 16px from the top left, `--panel`, 12px padding, 6px corners, above everything |
| Target size | In the design, every control is at least 44px high. Keep that. Links inside sentences are at least 24px |
| Forced colours | Controls keep their borders. The chosen answer keeps its check, and the current stage is underlined |
| Widths | The design has no sideways scrolling at 320, 375, 768, 1024 or 1440px. The new parts must not add any. Only code blocks may scroll |
| Movement | None. The plus changes at once. No smooth scrolling |

## 8. Without JavaScript

Everything can be read. The menu and expanders are plain HTML. All nine stages show in order, the list links to them, and both questions show every reason as text. The theme follows the system, and the theme switch stays hidden. Scripts add the theme switch, the stage view with Back and Next, the two questions, closing the menu (on a link, on Escape, when focus leaves) and opening details for print.

## 9. Print

- Always the light colours. Hero on white with navy text, no artwork.
- Hide: header links, theme switch, menu, skip link, stage list, Back and Next, short label, icons in buttons, "Back to" links.
- The case label is not sticky and has a border. The closing band prints as a 2px navy line, and the toolkit starts on a new page.
- Print all nine stages and every reason: in the print styles, show `.stage[hidden]` and the hidden reasons.
- Open every `<details>` in a `beforeprint` handler, and put it back in `afterprint`. Also set `details::details-content { content-visibility: visible; block-size: auto }` for browsers that support it.
- Do not break inside a card, job, table row or code block, or after a heading. Code wraps.
- Print the address after the LinkedIn and GitHub links.

## 10. Favicon and social image

**Favicon** (`assets/favicon.svg`): the logo tile. The strokes are thicker than in the header, so they stay visible at 16px.

```html
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">
  <rect width="32" height="32" rx="6" fill="#ffcf24"/>
  <g transform="translate(4 4)" fill="none" stroke="#15152e" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
    <rect x="7" y="8" width="10" height="12" rx="5"/>
    <path d="M9 8V6a3 3 0 0 1 6 0v2M12 12v8M3 9l4 2m10 0 4-2M3 15h4m10 0h4M4 21l4-3m8 0 4 3"/>
  </g>
</svg>
```

**Social image** (`assets/social.png`, 1200x630): the light hero. Yellow background, 80px margins. On the left, the small line at 22px, the `h1` text at 84px, then name and role at 30px. On the right, the artwork at 400px. Nothing from the made-up case, because a preview has no room to explain it. Alt text: `[alt]`.

`theme-color`: `#ffffff` for light and `#15152e` for dark, as now.

## 11. Checks before the owner sees it

1. Compare the home page with the Figma design, and "See me test" with the mock, section by section, in both themes. List any difference that is not in section 2 or the gap list.
2. Test 320px, 200% text and 400% zoom, including stages 2, 6, 7 and 9 with their expanders open.
3. Go through both pages by keyboard and look for the outline on every control, mostly the filled buttons.
4. Choose a theme on one page and open the other two.
5. Scroll "See me test" from top to bottom. The label must start with the case, leave together with the closing band, and never cover the toolkit.
6. Open a link to stage 7. Then use Next, the list, the browser's Back button and reload. Each time, one stage shows, and it is the right one.
7. Print both pages, and read both with JavaScript off.
