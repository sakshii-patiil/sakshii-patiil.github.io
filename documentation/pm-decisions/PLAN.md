# Plan: Sakshi Patil portfolio

Version 4, 2026-12-24, after the owner chose their own Figma design for the home page (D32) a new mock for the second page (D33) and real work as its story (D34). It describes the redesign. The live site stays as version 3 until the owner approves the built redesign. All facts come from `team/BRIEF.md`. If this plan and the brief disagree on a fact, the brief wins.

## Goal and audience
A recruiter with no QA background should know the role, experience and strongest results within 10 seconds, in plain words. A QA lead should find real technical depth in the expanders and on the "See me work" page. LinkedIn is one click from the first screen; LinkedIn and GitHub are both in Contact.

Two pages, `docs/index.html` and `docs/see-me-work.html`, plus `docs/404.html`. The home page follows the owner's Figma design, and "See me work" follows the owner's mock. The words come from [round-4-content.md](../ux-designs/round-4-content.md), which is the source for all copy.

## Home page, in order
Up to about 450 visible words. Tools and extra detail sit in closed "Technical details" expanders.

| # | Section | Purpose |
|---|---|---|
| 1 | Header | Name, menu, theme button, skip link. "See me work" opens the second page and has no highlight |
| 2 | Hero | What I do in one line, then name, role, years, place and domains. LinkedIn and "See my results" |
| 3 | Results | Three numbers, each with its employer: 31%, 35%, 55% |
| 4 | Featured work | Short EdPlus feature: headline, one result and a button to "See me work" |
| 5 | Experience | Three roles, newest first, one or two plain sentences each |
| 6 | Projects | Three projects, a link to the public code, then robotics and the film link |
| 7 | Skills | Four groups, then degrees and certifications in one compact row, and a link to the full toolkit |
| 8 | Contact | LinkedIn and GitHub |

A resume button is not decided. Its places are marked in the copy file, and nothing shows until the owner decides.

## See me work page, in order
Real work at EdPlus, told only with facts from the resume.

1. **Opening:** "What you get when you hire me", three cards and a button to the story.
2. **Label:** "Real work. Described without employer data, screens or code." It stays in view through the story.
3. **Story header:** problem, what I did and result, with three cards: before, after and live enrollment.
4. **How I did it:** five parts, one shown at a time, with a list, Back and Next. Each has one takeaway, with technical details in an expander. The page says they are not a timeline.
5. **Results:** one line each for State Street and Deloitte.
6. **Code you can open:** four public repositories, and this site's own audits and decisions.
7. **Toolkit:** every testing skill in the brief.
8. **Closing:** one line, LinkedIn and a link to the home page results.

Voice: first person, plain, findings first. No employer systems, data or internal details, and no invented steps.

## Requirements
"Widths" means 320, 375, 768 and 1440px.

**Content**
- **R1 Accuracy** (dev; qa verifies). Every name, date, number and link matches the brief. Each metric sits with its own role or project, worded no more strongly. The AI project mentions human review. Nothing on either page is invented, and the made-up login case is not used.
- **R2 Completeness** (dev). Both pages contain every section and item in `round-4-content.md`, in order and in its words, including every role, project, repository, degree and certification. The home page shows up to about 450 words with expanders closed.
- **R3 Links** (dev). Outbound links use only the brief's URLs, plus the `documentation/qa-audits` and `documentation/pm-decisions` folders in the site's own repository. Links between the two pages, including the second page's links to home page sections, work. Each has a descriptive name and opens the right destination. Repository links are checked after publishing. LinkedIn blocking automated requests is not a failure; check the URL text exactly.

**Design**
- **R4 Visual system** (ui). `DESIGN.md` follows the owner's Figma design for the home page and the owner's mock for "See me work", and defines tokens, type scale, spacing, components, states and every section of both pages at 375 and 1440, with notes for 320 and 768. The dev needs no unstated value.
- **R5 Originality** (ui). The bug mark and hero artwork follow the Figma design as inline SVG, used with restraint. No stock art, photos or copied film frames.

**Responsive**
- **R6** (ui, dev). At all Widths there is no horizontal page scroll, clipped text or overlap, and every section link is reachable. Content also works at 200% zoom.

**Themes**
- **R7** (ui, dev). Light and dark both cover every component on both pages, and the choice carries over between them. First visit follows the system setting. The toggle overrides it, survives reload, exposes its state to assistive technology, and causes no flash of the wrong theme. The page still works if storage is blocked.

**Accessibility (WCAG 2.2 AA)**
- **R8 Contrast** (ui, dev). Text is at least 4.5:1 (large text 3:1); control boundaries and focus indicators at least 3:1, in both themes. Yellow and coral are not text colours on light backgrounds.
- **R9 Keyboard and structure** (dev). Everything works by keyboard with visible focus that the header does not cover. One h1 per page, no skipped heading levels, landmarks, a working skip link, `lang="en"`. Targets are at least 24x24px, main actions 44px high.
- **R10 Expanders and parts** (dev). Expanders work by keyboard and expose open or closed to assistive technology. Data tables are real tables with headers and can be read at 320px. The list of parts shows the current one in text or semantics, not only colour. Changing part moves focus to that part's heading.
- **R11 Motion** (ui, dev). With reduced motion set, there is no non-essential movement or smooth scrolling. Nothing loops for more than 5 seconds.

**See me work page**
- **R12 Behaviour** (dev). Part 1 shows first, and the list, Back and Next reach all five parts. Nothing is stored or sent. Every number agrees with the home page and the brief.

**Performance**
- **R13** (dev). First load of each page is at most 300KB transferred, with at most 25KB of uncompressed JavaScript (content is HTML, and scripts only control it). Local mobile Lighthouse: performance at least 90, accessibility and SEO at least 95, CLS at most 0.1. No console errors. If Lighthouse is unavailable, qa records size, CLS and console results and says so.

**Privacy**
- **R14** (dev; qa verifies). No phone, email, home address, employer system names or internal details anywhere in the public repository: files, comments, image metadata, commit author details, issues and workflow logs. No analytics, cookies or contact form. Loading the page makes no third-party request, so fonts are self-hosted with their licence. Only the theme choice is stored.

**SEO and social**
- **R15** (ui designs the image; dev). Each page has its own title, description and canonical address, and both are in the sitemap. Also Open Graph and Twitter card tags, a 1200x630 PNG with alt text and an absolute URL, favicon, `robots.txt`, `sitemap.xml`, and valid Person JSON-LD using only brief facts.

**Resilience**
- **R16 404** (ui, dev). `404.html` is on-brand, says the page was not found, and links home. It must also render at a nested missing URL, so use root-absolute paths or inline assets there. Mark it `noindex`.
- **R17 No JavaScript** (dev). With scripts off, all content and links are visible. The theme follows the system and the toggle is hidden. Expanders still open. All five parts show in order, with no dead controls.
- **R18 Hosting** (dev). `docs/` runs as is, with no build step. Include `.nojekyll`. Paths in both pages are relative.
- **R21 Checks and publishing** (dev; qa verifies). GitHub Actions run the automated checks on every pull request and every push to `main`. A second step publishes `docs/` to GitHub Pages only when the checks pass on `main`, and only after the PM's first go. Workflows use the least permissions they need and no stored secrets. A failed check blocks publishing and leaves the live site unchanged.

**Testing**
- **R19** (qa). The audit gives pass, fail or not tested for R1 to R18, R20 and R21, each with evidence. Automated checks are repeatable where practical. Anything not run is listed, never implied as passed.

**Documentation**
- **R20** (all; qa verifies). The sets below exist under `documentation/` and match the files and results they describe. They are public, so R14 applies. The daily update is written every day; the others are updated as work happens. Record only work really done. Local links between documents work.

| Set | Path | Owner | Accepted when |
|---|---|---|---|
| UX designs | `ux-designs/DESIGN.md` | ui | Matches the built site; later design changes are noted with a date |
| PM decisions | `pm-decisions/PLAN.md`, `DECISIONS.md` | pm | Each decision has a number, date, reason and rejected alternatives; includes go or no-go |
| Dev logs | `dev-logs/2026-12-24.md` | dev | Each entry gives what changed, files, why, and the requirement or bug closed; known gaps listed |
| QA audits | `qa-audits/2026-12-24-audit.md` | qa | Meets R19; bugs and retests are in the same file |
| Test cases | `qa-audits/TEST-CASES.md` | qa | Readable without the scripts. Each case has an id, requirement, priority, preconditions, steps, test data and expected result, and says whether it is automated or manual. Every requirement QA tests has at least one case. Results stay in the audit |
| Daily updates | `daily-updates/YYYY-MM-DD.md`, from `2026-12-24.md` | pm for 2026-12-24; then a scheduled GitHub Actions workflow (built by dev) | One dated entry every day: done, decisions, open bugs, next. On a day with no work, the entry simply says so. The workflow is scheduled for 9 PM America/New_York and dates entries by New York time |

Dev logs and QA audits get a new dated file on each later day with that work. Daily updates get one every day, with or without work.

Work is tracked as GitHub issues in the site's repository, created from [github-plan.json](github-plan.json). This plan stays the source for scope and acceptance criteria.

### Managing the board
The PM manages the issues on a GitHub Projects board, "Portfolio website", on the owner's profile. It starts private, and the owner can change that.

- **To do** to **In progress** when work really starts.
- **Waiting for owner** when only the owner can unblock it. A comment states the exact question.
- **In QA** when the assignee has finished and linked the evidence. Failed checks move it back to In progress.
- **Done**, and the issue closed, when every acceptance criterion is met. The PM closes issues. Site changes and bugs need QA's verification first. Dev never closes its own bugs, and the owner can close anything.
- **Bugs:** each QA bug becomes one issue with the `bug` and severity labels, the audit's bug id, requirement, steps, expected and actual. S1 is P0, S2 is P1, S3 and S4 are P2. An S1 or S2 blocks release whatever its priority.
- **Where things go:** issues hold status, questions and short links to evidence. `documentation/` holds the plan, decisions, design, logs and full audits. Link instead of copying. Both must be safe to publish.
- The PM checks the board after each hand-off and before the daily update.

## Hand-off order
1. **ui** updates `documentation/ux-designs/DESIGN.md` from the Figma design. **pm** writes the copy.
2. **dev** builds `docs/` on a separate branch, self-checks every dev requirement, and logs the work and known gaps.
3. **qa** tests and files bugs in the audit.
4. **dev** fixes and logs; **qa** re-tests each fix and nearby areas. Repeat until the gate is met.
5. The owner reviews the built version. **pm** then records go or no-go. On a go, GitHub Actions publish the site. After publishing, **qa** smoke-tests the live URL: page, assets, links, 404 and social image.
6. **pm** writes the daily update.

## Severity and release gate
- **S1 Blocker:** private data exposed, false claim, invented work presented as real, page does not load, main content or contact unavailable.
- **S2 Major:** a requirement fails for a whole width, theme, input method or feature; a WCAG AA failure; a broken link.
- **S3 Minor:** limited defect with an easy workaround.
- **S4 Cosmetic:** small visual polish.

**Go** needs zero open S1 or S2, R1 to R18 tested, the R21 checks passing, every open S3 or S4 listed with a reason, and the R20 documents current (the daily update follows release). "Not tested" on R1, R3, R9, R12 or R14 is a no-go.

## Out of scope
Contact form, blog, CMS, analytics, custom domain, photos, testimonials, client logos, translations, frameworks, pages beyond the two above, a second interactive feature, live AI calls, scores or badges, and embedding the film (link only).

## Assignments
**ui:** Own R4 and R5, and the design side of R6, R7, R8, R11, R15 and R16. Turn the Figma design and the mock into exact values in `DESIGN.md` for both pages and both themes. Specify every state: each part, expander open and closed, no JavaScript; also cards at 320 and 375. Calculate contrast for every text and background pair.

**dev:** Own R1 to R3, R9, R10, R12 to R14, R17, R18 and R21, and build R6 to R8, R11, R15 and R16 from the design. Write plain HTML, CSS and small scripts, not the design tool's framework code. If the design conflicts with a requirement, follow the requirement and note it in the dev log.

**qa:** Own R19 and verify everything. Update `TEST-CASES.md` for the two pages first. Start with facts, labels and privacy (R1, R14), then the "See me work" page, then Widths in both themes, keyboard, reduced motion, no JavaScript, 404 and performance. File bugs with id, severity, requirement, steps, expected and actual. Do not edit site code.
