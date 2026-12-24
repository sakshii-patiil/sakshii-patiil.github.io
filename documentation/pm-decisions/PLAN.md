# Plan: Sakshi Patil portfolio

Version 3, 2026-12-24, after the owner's feedback on mockup 1 and the owner's choice of a login page case. All facts come from `team/BRIEF.md`. If this plan and the brief disagree on a fact, the brief wins.

## Goal and audience
Recruiters should know the role, experience, stack and strongest results within 10 seconds. Hiring managers should see how I handle a critical bug, report it and use AI within 3 minutes. Both should reach LinkedIn or GitHub in one click from the first screen or the contact section.

**Focus:** how a critical bug is handled from start to finish. Show ownership, risk judgement, trade-offs and clear communication. Titles, leadership and years of experience stay exactly as the brief gives them.

One page, `docs/index.html`, plus `docs/404.html`. Look: related to the owner's film (its palette, flat shapes, a bug motif), but original. The tone is a live investigation: focused and precise, with less cartoon and no game.

## Sections, in order
Copy is first person, plain and specific. Lead with the risk or problem, then what I did, then the result. No superlatives, buzzwords, AI hype, skill percentages or third-person pronouns.

| # | Section (id) | Purpose and copy direction |
|---|---|---|
| 1 | Header | Name, section links, theme toggle, skip link |
| 2 | Hero (`top`) | h1 is the name; then role, 3+ years, Massachusetts. Line: "I trace critical bugs to their cause, verify the fix, and automate the checks that guard the release. AI speeds up my test design. I review what it suggests." Actions: LinkedIn (primary), GitHub, "Open the case file". The visual previews the sample incident and carries its label |
| 3 | Results (`results`) | Compact strip of four, each with its source: post-release trade settlement defects reduced by 31% (State Street); full regression from multiple days to 2 hours (EdPlus at ASU); automated regression coverage across core clinical modules expanded by 55% (Deloitte); test creation and script maintenance 35% more efficient with an AI testing agent (EdPlus at ASU) |
| 4 | Experience (`experience`) | Three roles, newest first: employer, title, place, dates, domain, at most 4 bullets each. Start with critical work: race conditions, urgent hotfixes, high-severity defects. Merge bullets, but keep every metric in the brief |
| 5 | Case file (`case`) | The signature feature. See below |
| 6 | Reporting and documentation (`reporting`) | The finished sample report from the case, then what I report and document in real work. See below |
| 7 | AI in testing (`ai`) | How I use it, measured results, and where I review. See below |
| 8 | Projects and code (`projects`) | The cloud API and mobile projects: problem, what I built, tools, result where the brief has one. Then three repositories as a short list, not linked to the projects. The AI project and `agentic-test-generator` appear in section 7 only |
| 9 | Robotics (`robotics`) | Short: role, 40+ member team, All India Rank 5, Stage 1 documentation rank, hardware debugging. Credit ranks to the team. Link the film |
| 10 | Skills and education (`background`) | Grouped skills, two degrees, three certifications |
| 11 | Contact (`contact`) | One sentence inviting a message; LinkedIn and GitHub. The line "I break software on purpose, so your users don't do it by accident." moves here |

## Signature feature: the case file
A made-up login page with account lockout. The page locks the account, but the login API still lets it in. Visitors follow the work through nine named stages and make two decisions: which missing answer is the biggest risk, and whether to release.

**Label, always visible in the case, and repeated on the hero preview and the report:** "Sample case. The product, accounts, tickets and results are made up. No AI runs on this page." Below 1024px, only the first two words, "Sample case.", stay in view while scrolling.

**Voice:** a tester's working file, not a lesson. Present tense, short notes, findings and reasons first. Do not explain what a test plan or an API is. Never write it as something that happened at an employer.

**Hero preview:** ticket DEMO-117, Critical, "Release on hold", and three lines: "Page: locked. API: signed in. Database: locked, with a new session."

### 1. User story and Jira ticket
DEMO-101, Story, High: "As an account holder, I want my account locked after repeated failed sign-ins, so that nobody can keep guessing my password."
1. A correct email and password sign the user in.
2. A wrong password shows "Email or password is incorrect."
3. After 5 failed attempts in a row, the account is locked.
4. A locked user sees "Your account is locked. Reset your password to unlock it."

### 2. What the story does not say
Opening line: "The criteria are clear. The risk is in what they leave out."

**Decision 1: "Which missing answer is the biggest risk?"**

| Choice | Result |
|---|---|
| Does a successful sign-in reset the count? | Worth asking. A wrong answer locks real users too early, but it is visible and recoverable |
| **Where is the lock enforced: the page or the server?** | **Biggest risk.** If only the page enforces it, anyone who calls the API goes around it |
| Does the locked message reveal that an account exists? | A real exposure, but it does not let anyone in. Raise it separately |

Also open: do sessions that already exist end when the account locks?

Outcome, added to DEMO-101 before testing (with scripts on, shown only once an answer is checked or shown): a successful sign-in resets the count, and new criterion 5: "The login API refuses a locked account with the same reply for a right or wrong password, and creates no session." The same reply matters, because a different one would confirm a guessed password.

### 3. Test plan
- **Risks, highest first:** lock bypass (API and database); wrong lock count (4th, 5th and 6th attempt); a locked user cannot recover (reset unlocks the account).
- **Exit:** all five criteria pass at the right level, and no critical bug is open.
- **Not covered:** load, and attacks spread across many accounts.

**AI-drafted ideas, with my verdicts**

| Draft | Verdict and reason |
|---|---|
| Try 4, 5 and 6 failed attempts | **Keep.** It covers both sides of the limit |
| Use the correct password on a locked account and expect the locked message on the page | **Change.** The page alone proves little. I add the same check at the API and in the database |
| Check that the account unlocks after 30 minutes | **Reject.** The story has no such rule. The draft made it up |

### 4. Test data
| User id | Account | Starting state | Used for |
|---|---|---|---|
| 101 | ana@example.com | Active, 0 failures | Normal sign-in |
| 102 | ben@example.com | Active, 4 failures | The 5th failure |
| 103 | cora@example.com | Active, 0 failures | Lock through the page, then check the API and database |
| 104 | dan@example.com | Locked | Wrong password while locked |

Setup creates the accounts and generates the passwords. They are never written in the test or report; show only `validPassword` and `wrongPassword`.

AI draft: "Reuse one locked account in every test." **Reject.** Parallel tests would change each other's data.

### 5. Exploratory testing
**Charter:** explore lockout with wrong, right and repeated sign-ins, to find out where the lock really lives.
- Cora's 5th wrong password at 14:02:10 shows the locked message. Criteria 3 and 4 look fine.
- After a reload, the correct password still shows the locked message.
- **The clue:** the network panel shows a call to `POST /api/lock-status`, but none to `POST /api/login`. The page is stopping the sign-in itself. Next question: what does the API do without the page?

### 6. REST Assured API checks
Sign-ins are `POST /api/login`, on build 41. After Ben's 5th failure, `POST /api/lock-status` confirms the lock, because the login reply on this build cannot show it.

| Account and password | Expected | Actual |
|---|---|---|
| Ana, correct | 200 and a session | 200 and a session. Pass |
| Ben, wrong (5th failure) | 401, then locked | 401, then locked. Pass |
| Dan, locked, wrong | 403 `ACCOUNT_LOCKED` | 401. **Fail** |
| Cora, locked, correct | 403 `ACCOUNT_LOCKED`, no session | 200 and a session. **Fail, critical** |

```java
given()
  .contentType(ContentType.JSON)
  .body(Map.of("email", "cora@example.com", "password", validPassword))
.when()
  .post("/api/login")
.then()
  .statusCode(403)
  .body("code", equalTo("ACCOUNT_LOCKED"))
  .body("sessionToken", nullValue());
```
Result: `Expected status code <403> but was <200>.`

### 7. Database validation
```sql
SELECT u.id, u.is_locked, u.locked_at,
       s.id AS session_id, s.created_at
FROM users u
LEFT JOIN sessions s
  ON s.user_id = u.id AND s.created_at > u.locked_at
WHERE u.email = 'cora@example.com';
```

| id | is_locked | locked_at | session_id | created_at |
|---|---|---|---|---|
| 103 | true | 14:02:10 | 9001 | 14:05:32 |

Expected: no session after the lock. Actual: session 9001. The lock is saved correctly, and the login API never reads it. That rules out a display fault or a failed save.

### 8. Reporting
Bug DEMO-117, linked to DEMO-101: "Locked account can still sign in through the login API." Critical: lockout can be bypassed, so password guessing can continue.

**Decision 2: "Release or hold?"**

| Choice | Result |
|---|---|
| Release: the page shows the lock, and most people use the page | Not safe. The lock is there to stop attackers, and they do not need the page |
| Release now and fix it later as a known issue | Reasonable for a bug with a workaround. This has none, and criterion 5 fails |
| **Hold until the API refuses locked accounts and the fix is verified** | **My call.** The cost is a later release. The fix is in one place and the retest is focused. If the date cannot move, ship without the lockout feature and do not announce it |

Then a link to the full report in the next section.

### 9. Automation
Fix in build 42: the login API checks the lock on the server before it creates a session.

| Check | Level | Build 41 | Build 42 |
|---|---|---|---|
| Locked account, correct password: 403, and no new session in the database | REST Assured and SQL | Fail | Pass |
| Locked account, wrong password, such as a 6th attempt: the same 403 reply | REST Assured | Fail | Pass |
| 4th failure leaves the account open; 5th locks it, checked in `is_locked` | REST Assured and SQL | Pass | Pass |
| Successful sign-in resets the count: 4 more failures leave the account open | REST Assured and SQL | Pass | Pass |
| Password reset unlocks the account, checked in `is_locked` | REST Assured and SQL | Pass | Pass |
| Locked message appears | Playwright, one test | Pass | Pass |

The count-reset check starts from an account with 4 failures; otherwise 4 more would prove nothing.

The API checks run on every pull request, because that is where the rule lives. One page test is enough for the message. Exploring stays manual.

**Release call: go for build 42.** Still open: whether existing sessions should end at lock, and whether the message reveals that an account exists. Both are with the product owner. Any other route that creates a session needs the same check.

### Behaviour
- All stages are in the HTML. JavaScript turns them into a stepper: a list of the nine stage names plus Back and Next. No stage is locked.
- Each decision uses radio buttons, a "Check my answer" button and "Show the answer". A choice shows its result in text, and visitors can choose again. Checking with nothing selected asks for a choice. There is no score.
- "Start over" clears both decisions, hides the stage 2 outcome and returns to stage 1. A new choice in stage 2 also hides the outcome. Nothing is stored or sent.
- Changing stage moves focus to that stage's heading.

## Reporting and documentation section
- **Sample report** for DEMO-117, labelled, readable in under a minute: title, severity, impact, steps, expected, actual, evidence, root cause, fix, verification, release decision, open risk, prevention. It uses the values above and adds no new ones. Release decision: hold build 41, go for build 42. Prevention: ask "Where is this rule enforced?" in story review, and run the locked-account API check on every pull request.
- **In my work:** Allure reports from CI (State Street); root causes in Jira and Confluence with execution traces, HAR logs and test coverage metrics (EdPlus); defect lifecycles in Jira (Deloitte). TestRail-ready exports belong to the AI project; SNS notifications and S3 artifacts to the cloud API project.
- **See it for real:** this site's own QA audits and decisions, linked to the public repository.

## AI in testing section
- **Flow, as text and a simple visual:** requirement, AI drafts, I review against the requirement, automate, run in CI. The review step is the most prominent.
- **At EdPlus:** an AI testing agent parses user stories, generates edge cases and assists with locator maintenance. Test creation and script maintenance were 35% more efficient. A person reviews its suggestions.
- **My project:** AI-Assisted Test Case Generation, with dates and tools. Test design time down 40%, edge-case coverage up 25% over hand-written suites, after human review against requirements.
- **Code:** `agentic-test-generator`, not tied to either item above.
- **This site:** built with PM, UI, Dev and QA AI agents that I directed as owner.
- State one limit plainly: AI suggestions can be wrong, so none is accepted without review.

## Requirements
"Widths" means 320, 375, 768 and 1440px.

**Content**
- **R1 Accuracy** (dev; qa verifies). Every name, date, number and link matches the brief. Each metric sits with its own role or project, worded no more strongly. AI work mentions human review. The case, its preview and the report are labelled as made up, and nothing in them reads as an employer incident or my record.
- **R2 Completeness** (dev). All 11 sections appear in order, with every role, project, repository, degree and certification. The reporting and AI sections contain every item listed for them above.
- **R3 Links** (dev). Outbound links use only the brief's URLs, plus the `documentation/qa-audits` and `documentation/pm-decisions` folders in the site's own repository. Each has a descriptive name and opens the right destination. Repository links are checked after publishing. LinkedIn blocking automated requests is not a failure; check the URL text exactly.

**Design**
- **R4 Visual system** (ui). `DESIGN.md` defines tokens, type scale, spacing, components, states and every section at 375 and 1440, with notes for 320 and 768. The dev needs no unstated value.
- **R5 Originality** (ui). An original bug illustration, supplied as SVG geometry or precise drawing instructions, recurs in at least the hero and case file, used with restraint. No stock art, photos or copied film frames.

**Responsive**
- **R6** (ui, dev). At all Widths there is no horizontal page scroll, clipped text or overlap, and every section link is reachable. Content also works at 200% zoom.

**Themes**
- **R7** (ui, dev). Light and dark both cover every component. First visit follows the system setting. The toggle overrides it, survives reload, exposes its state to assistive technology, and causes no flash of the wrong theme. The page still works if storage is blocked.

**Accessibility (WCAG 2.2 AA)**
- **R8 Contrast** (ui, dev). Text is at least 4.5:1 (large text 3:1); control boundaries and focus indicators at least 3:1, in both themes. Yellow and coral are not text colours on light backgrounds.
- **R9 Keyboard and structure** (dev). Everything works by keyboard with visible focus that the header does not cover. One h1, no skipped heading levels, landmarks, a working skip link, `lang="en"`. Targets are at least 24x24px, main actions 44px high.
- **R10 Case accessibility** (dev). The stage list shows the current stage in text or semantics, not only colour. Data tables are real tables with headers and can be read at 320px. Code blocks scroll inside themselves and can be reached by keyboard. Each decision is a labelled radio group. Results are announced through a live region.
- **R11 Motion** (ui, dev). With reduced motion set, there is no non-essential movement or smooth scrolling. Nothing loops for more than 5 seconds.

**Case file**
- **R12 Behaviour** (dev). All nine stages, both decisions with three choices each, Back, Next, Show the answer, Start over and an empty check behave as described above. Accounts, ids, times, status codes, builds and results agree across the hero preview, stages, code, SQL and report.

**Performance**
- **R13** (dev). First load is at most 300KB transferred, with at most 25KB of uncompressed JavaScript (unchanged: the case content is HTML, and scripts only control it). Local mobile Lighthouse: performance at least 90, accessibility and SEO at least 95, CLS at most 0.1. No console errors. If Lighthouse is unavailable, qa records size, CLS and console results and says so.

**Privacy**
- **R14** (dev; qa verifies). No phone, email, home address, employer system names or internal details anywhere in the public repository: files, comments, image metadata, commit author details, issues and workflow logs. No analytics, cookies or contact form. Loading the page makes no third-party request, so fonts are self-hosted with their licence. Only the theme choice is stored.

**SEO and social**
- **R15** (ui designs the image; dev). Unique title and description, canonical `https://sakshii-patiil.github.io/`, Open Graph and Twitter card tags, a 1200x630 PNG with alt text and an absolute URL, favicon, `robots.txt`, `sitemap.xml`, and valid Person JSON-LD using only brief facts.

**Resilience**
- **R16 404** (ui, dev). `404.html` is on-brand, says the page was not found, and links home. It must also render at a nested missing URL, so use root-absolute paths or inline assets there. Mark it `noindex`.
- **R17 No JavaScript** (dev). With scripts off, all content and links are visible. The theme follows the system and the toggle is hidden. The case reads top to bottom as a full case study, with every choice explained and no dead controls.
- **R18 Hosting** (dev). `docs/` runs as is, with no build step. Include `.nojekyll`. Paths in `index.html` are relative.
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
1. **ui** revises `documentation/ux-designs/DESIGN.md` and the mockups. The owner approves them before dev starts.
2. **dev** builds `docs/`, self-checks every dev requirement, and logs the work and known gaps.
3. **qa** tests and files bugs in the audit.
4. **dev** fixes and logs; **qa** re-tests each fix and nearby areas. Repeat until the gate is met.
5. **pm** records go or no-go. On a go, GitHub Actions publish the site. After publishing, **qa** smoke-tests the live URL: page, assets, links, 404 and social image.
6. **pm** writes the daily update.

## Severity and release gate
- **S1 Blocker:** private data exposed, false claim, sample case presented as real, page does not load, main content or contact unavailable.
- **S2 Major:** a requirement fails for a whole width, theme, input method or feature; a WCAG AA failure; a broken link.
- **S3 Minor:** limited defect with an easy workaround.
- **S4 Cosmetic:** small visual polish.

**Go** needs zero open S1 or S2, R1 to R18 tested, the R21 checks passing, every open S3 or S4 listed with a reason, and the R20 documents current (the daily update follows release). "Not tested" on R1, R3, R9, R12 or R14 is a no-go.

## Out of scope
Résumé download, contact form, blog, CMS, analytics, custom domain, photos, testimonials, client logos, translations, frameworks, extra pages, a second interactive feature, live AI calls, scores or badges, and embedding the film (link only).

## Assignments
**ui:** Own R4 and R5, and the design side of R6, R7, R8, R11, R15 and R16. Revise `DESIGN.md` and the mockups. Make the page feel like a critical investigation in progress, using hierarchy, evidence and status, not alarm effects. Replace the form, jar game and oversized decoration. Make results compact so experience starts sooner. Specify every case state: each stage, nothing selected, other choice, best choice, answer shown, no-JS; also the report, AI flow, data tables and code blocks at 320 and 375. Calculate contrast for every text and background pair.

**dev:** Start after owner approval. Own R1 to R3, R9, R10, R12 to R14, R17, R18 and R21, and build R6 to R8, R11, R15 and R16 from the design. Write the full case as semantic HTML first, then CSS, then the theme and stepper scripts. If the design conflicts with a requirement, follow the requirement and note it in the dev log.

**qa:** Own R19 and verify everything. Start with facts, labels and privacy (R1, R14), then the case in every state and its consistency with the report, then Widths in both themes, keyboard, reduced motion, no-JS, 404 and performance. File bugs with id, severity, requirement, steps, expected and actual. Do not edit site code.
