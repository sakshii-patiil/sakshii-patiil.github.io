# PM decisions

Decisions made while writing [the plan](PLAN.md). Requirements set by the owner or the brief, such as GitHub Pages hosting and this documentation, are not listed as PM decisions. Owner decisions that change the plan are listed and marked.

## D1. One page plus a 404
- **Date:** 2026-12-24
- **Decision:** Put all content on one page with section links.
- **Reason:** Recruiters skim, and the content fits one page.
- **Rejected:** Separate pages for each project, which add clicks without adding facts.

## D2. Results and demo before experience
- **Status:** Replaced by D12 on 2026-12-24
- **Date:** 2026-12-24
- **Decision:** Show three attributed results, then the demo, then the full work history.
- **Reason:** Evidence and testing approach should appear early.
- **Rejected:** Résumé order, which puts the most distinctive content too far down.

## D3. "Break this form" is the one interactive feature
- **Status:** Replaced by D11, then D16, on 2026-12-24
- **Date:** 2026-12-24
- **Decision:** Build a fictional form with a visible spec and three planted bugs: boundary, data type and negative.
- **Reason:** It lets visitors do some testing, and is small enough for one developer.
- **Rejected:** A simulated test-run dashboard, because invented results could look like real ones; a second interactive feature, because of cost and page weight.

## D4. The demo is always labelled
- **Status:** Principle kept; the label now covers the case file (D11, D16)
- **Date:** 2026-12-24
- **Decision:** State beside the form that it is made up, the bugs are planted, and nothing typed is sent or saved.
- **Reason:** Nobody should mistake it for real product work or data collection.
- **Rejected:** Revealing this only after the bugs are found.

## D5. No résumé download
- **Date:** 2026-12-24
- **Decision:** Leave it out of this release.
- **Reason:** Phone, email and address must stay off the site, and contact is limited to LinkedIn and GitHub.
- **Rejected:** Publishing the existing file. A version without private details can be considered if the owner wants one.

## D6. No third-party requests on page load
- **Date:** 2026-12-24
- **Decision:** Self-host fonts and link to the intro film without embedding it.
- **Reason:** Better privacy and speed, with fewer things that can fail.
- **Rejected:** A hosted font service and an embedded film.

## D7. Public repositories stay separate from projects
- **Status:** Amended by D14 on 2026-12-24: the separation stays, the separate section does not
- **Date:** 2026-12-24
- **Decision:** Give the four repositories their own section, with no implied connection to the three projects.
- **Reason:** The brief does not connect them.
- **Rejected:** Adding repository links to project cards that look similar.

## D8. Different path rule for the 404 page
- **Date:** 2026-12-24
- **Decision:** Allow root-absolute paths or inline assets in `404.html`; keep relative paths in `index.html`.
- **Reason:** The 404 page can appear at any nested address, where relative paths would break.
- **Rejected:** Relative paths everywhere.

## D9. Release gate
- **Date:** 2026-12-24
- **Decision:** Release only with no open S1 or S2 bugs. Facts, links, keyboard use, the demo and privacy must have been tested.
- **Reason:** A testing portfolio must meet its own standard, and untested is not the same as passed.
- **Rejected:** Holding the release for every cosmetic bug; releasing with known major bugs.

## D10. A daily update every day (owner decision)
- **Date:** 2026-12-24
- **Decision:** The owner decided that one dated daily update is written every day. On a day with no work, it simply says so. An automatic daily run will write it once it is set up, after the repository exists.
- **Reason:** Owner's choice. It replaces the plan's earlier rule of writing entries only on days with work.
- **Rejected:** The earlier rule.

## Owner feedback on mockup 1
2026-12-24. The owner liked the direction and asked for more depth: one critical bug followed end to end, stronger reporting and documentation, and AI in testing. D11 to D15 respond to this.

## D11. A critical-bug case file replaces "Break this form"
- **Status:** The case file stays; its subject and stages were replaced by D16 on 2026-12-24
- **Date:** 2026-12-24
- **Decision:** Replace the form with one labelled, made-up S1 case: duplicate orders and charges caused by a race during a retry. It runs from triage to release decision, and the visitor chooses the root cause.
- **Reason:** The form showed only input checks. This case also shows containment, evidence, cause, trade-offs and release risk.
- **Rejected:** Adding harder bugs to the form, which would still be a bug hunt; retelling a real employer incident, which could expose internal details; locking stages, which would slow hurried readers.

## D12. Results and experience come before the case
- **Date:** 2026-12-24
- **Decision:** Order the page as results, experience, case, reporting, AI. Results become a compact strip of four, including one AI result. The hero previews the case.
- **Reason:** Recruiters reach real work sooner, while the critical-bug story still starts on the first screen. Replaces D2.
- **Rejected:** Case before experience, because a made-up example should not come ahead of real work.

## D13. Reporting has its own section
- **Date:** 2026-12-24
- **Decision:** Show the finished sample report, what I report and document in real roles, and links to this site's audits and decisions.
- **Reason:** The owner asked for it, and the public audits are evidence a reader can check.
- **Rejected:** A separate, unrelated sample report, which would repeat the case's work.

## D14. AI has its own section; other parts merge
- **Date:** 2026-12-24
- **Decision:** Gather AI work, results and human review in one section. Merge code into projects, and skills with education. Limit each role to four bullets.
- **Reason:** AI use becomes easy to see, and the page still has 11 sections.
- **Rejected:** Mentioning AI only in scattered bullets; a live AI feature, which would need outside requests and could give unchecked answers.

## D15. The work speaks for itself
- **Date:** 2026-12-24
- **Decision:** Open with critical bugs, verified fixes and reviewed AI use. Move the "I break software on purpose" line to Contact.
- **Reason:** It puts the depth the owner asked for on the first screen and stays within the approved facts.
- **Rejected:** Job titles or descriptions that go beyond the brief.

## D16. The case is a login page, tested from story to automation (owner decision)
- **Date:** 2026-12-24
- **Decision:** The owner chose a login page and the parts to show: user story, Jira ticket, test plan, test data, exploratory testing, REST Assured API checks, database validation, what the story does not say, reporting and automation.
- **Reason:** Owner's choice. It shows the whole process. It replaces the duplicate-charge case in D11.
- **Rejected:** The duplicate-charge case, which began at an alert and left out preparation.

## D17. The bug is a lockout that only the page enforces
- **Date:** 2026-12-24
- **Decision:** The page locks the account, but the login API accepts the correct password and creates a session.
- **Reason:** It is critical, easy to understand, and needs the page, API and database together to prove it.
- **Rejected:** Field validation bugs, which need only one layer to find and prove.

## D18. Question the story before planning
- **Date:** 2026-12-24
- **Decision:** Place "What the story does not say" second, right after the story and ticket. Preparation still comes before testing.
- **Reason:** The missing answer shapes the plan and leads to the bug. Asking late would make it look like luck.
- **Rejected:** Placing it after database validation, as in the owner's list. The owner can review the order in the next mockup.
- **Update, 2026-12-24:** The order was pointed out to the owner with mockup round 2. The owner did not ask to change it, so it stays.

## D19. Two decisions, no score
- **Date:** 2026-12-24
- **Decision:** Visitors choose the riskiest gap, then release or hold. AI drafts show my verdicts and are not interactive.
- **Reason:** These are the two points where judgement matters most.
- **Rejected:** A choice in every stage, which would turn the case into a quiz.

## D20. Build starts from mockup round 2
- **Date:** 2026-12-24
- **Decision:** Start the build from mockup round 2.
- **Reason:** The owner saw it and answered "great work", with no changes requested.
- **Rejected:** Another mockup round, because no changes were requested.

## D21. GitHub Actions check and publish the site
- **Date:** 2026-12-24
- **Decision:** GitHub Actions run the checks and publish `docs/` to GitHub Pages when they pass. The first publish waits for the PM's go.
- **Reason:** The owner asked for GitHub Actions. A failed check can then stop a broken version from going live.
- **Rejected:** Publishing straight from the `docs/` folder on every push, which would skip the checks. This was the earlier setup.

## D22. The plan is tracked as GitHub issues
- **Date:** 2026-12-24
- **Decision:** Track one issue per real piece of work, with role labels and two milestones. Finished work is added as closed issues that say it was done before the issue existed.
- **Reason:** The owner asked for the plan on GitHub. Issues show progress in public without repeating the whole plan.
- **Rejected:** One issue per requirement, which would create many small items that finish together.

## D23. The daily update is a scheduled workflow
- **Date:** 2026-12-24
- **Decision:** A GitHub Actions workflow writes the daily update, scheduled for 9 PM America/New_York. This is the automatic run described in D10.
- **Reason:** It runs beside the work it reports on, late enough to cover most of the day.
- **Rejected:** Writing every entry by hand, which is easy to miss.

## D24. The PM manages work on a GitHub Projects board (owner decision)
- **Date:** 2026-12-24
- **Decision:** Keep a "Portfolio website" board on the owner's profile, managed by the PM. It starts private. Five statuses include one for work waiting on the owner, and priorities run from P0 to P2.
- **Reason:** The owner asked for a project on their profile that the PM manages. The board shows at a glance what is moving and what needs the owner.
- **Rejected:** Issues and milestones alone (D22), which do not show who is waiting on whom. The issues stay and feed the board.

## D25. A readable test case document (owner request)
- **Date:** 2026-12-24
- **Decision:** QA writes the site's test cases in `documentation/qa-audits/TEST-CASES.md`, and the audit records the results against them.
- **Reason:** The owner asked about written test cases. A reader should be able to see what was tested without reading scripts.
- **Rejected:** Relying on the automated scripts and the audit alone.

## D26. A committed file records the first go (BUG-09)
- **Date:** 2026-12-24
- **Decision:** The site publishes only if `documentation/pm-decisions/release.json` on `main` contains `"go": true`, a date and a decision number. If the file is missing, invalid or says false, the checks still run and publishing is skipped without failing. The PM adds the file with the go decision. Setting it to false stops later publishing.
- **Reason:** The go is public, dated and tied to its reasons.
- **Rejected:** Relying on the Pages setting, which leaves no record; a reviewer approval on every publish, because only the first go needs one.

## D27. What each daily entry contains (BUG-10 and audit observation 6)
- **Date:** 2026-12-24
- **Decision:** Every entry has four parts. **Work done:** as now. **Decisions:** entries in this log with that date. **Open bugs:** every open issue labelled `bug`, whatever its age, with severity. **Next:** up to five other open issues from the earliest open milestone, marking those labelled `owner` or `blocked`. An empty part says "None recorded". A part that could not be read says so. A day without work still lists open bugs and next steps.
- **Commits:** every commit on `main` appears in exactly one entry, except the workflow's own. One that arrives too late for its own day's entry is listed on the day it is found, with its commit date.
- **Reason:** A reader can follow the project from the entries alone, and late pushes are not lost.
- **Rejected:** Reading the project board, which is private and needs an extra secret; text that guesses at progress.

## D28. Wording for the AI testing agent at EdPlus
- **Date:** 2026-12-24
- **Decision:** The site says "I designed and integrated an AI testing agent".
- **Reason:** It matches the owner's resume and the updated brief. It settles observation 4 in the QA audit.
- **Rejected:** "I built", which the brief did not support.

## D29. Agent profiles in the repository's Agents tab (owner request)
- **Date:** 2026-12-24
- **Decision:** Keep PM, UI, Dev and QA profiles for GitHub Copilot in `.github/agents/`. They point to the role files in `.claude/agents/`.
- **Reason:** The owner asked for the agents to appear in that tab. Pointing to one set of role files avoids two versions.
- **Rejected:** Copying the full role text into both folders.

## D30. Go for the first release
- **Date:** 2026-12-24
- **Decision:** Go. The site may be published to GitHub Pages.
- **Reason:** The release gate is met. No S1 or S2 bug is open, and BUG-01 to BUG-12 are closed after QA's retest. The suite has 110 passed, 0 failed and 6 skipped on Windows, and the checks also pass on GitHub (run 51664090473), which held publishing back because there was no release file. The privacy check came before the first push, and both documentation links open. The owner responded "great work" to the design and asked for GitHub Pages hosting.
- **Open bugs:** BUG-13 (S3): Firefox can partly cover a focused item. It is never fully hidden, and one arrow key press brings it back. BUG-14 (S4): the agent instructions disagreed about commits. The fix is made and waits for QA's retest. It does not affect the site.
- **Not tested:** a real phone, a screen reader, Safari, real browser zoom, Lighthouse, an accessibility engine such as axe, link order by keyboard in WebKit, the LinkedIn page itself, the scheduled daily run and the live site. The owner has not yet answered the two review questions, so their recorded defaults apply: release, and keep these gaps listed.
- **After publishing:** QA checks the live site. An S1 or S2 found there sets `go` to false until it is fixed. That stops new publishing but does not take the site down.
- **Rejected:** Waiting for the phone and screen reader checks. Automated layout, keyboard and structure checks cover part of that risk, and the phone script needs the live site.
- **Update, 2026-12-24 (R3 and LinkedIn):** The gate says that "not tested" on R3 is a no-go, and R3 was only partly tested. The original entry listed LinkedIn as untested but did not say that this touches the gate. LinkedIn blocks automated requests, so nobody has confirmed that the link opens the right profile. The go stands: R3 says this block is not a failure and asks for an exact check of the address, and the address matches the one the owner gave. The owner is being asked to open the link once. If it is wrong, it is an S2 bug and `go` is set to false until it is fixed.
- **Update, 2026-12-24 (live check):** QA has checked the live site and found no S1 or S2. BUG-14 is closed, and BUG-13 (S3) is the only open bug. The results and remaining untested items are in the [audit](../qa-audits/2026-12-24-audit.md#live-site-2026-12-24).

## D31. A real work example leads the new home page
- **Date:** 2026-12-24
- **Status:** Waiting for the owner's approval of the round 3 design and of the example's wording. Nothing on the live site changes before that.
- **Decision:** Yes, show one real example: the regression testing work at EdPlus at Arizona State University, told as problem, what I did and result. It comes straight after the first screen, before Results. The first screen's side panel shows its before and after instead of the made-up case.
- **Made-up login case:** It stays, still labelled as made up, as a short card after the AI section that links to its own page.
- **Backups:** State Street and Deloitte stay as short lines in Results and Experience, not as full stories.
- **To keep the page near 450 words:** Remove the EdPlus card from Results, the EdPlus result from Experience, and the small table and longer text from the made-up case.
- **Reason:** Real work is stronger evidence than a sample. This example needs no finance or healthcare knowledge, has a clear before and after, and covers both speed and quality. It follows D12, which puts real results ahead of the made-up case.
- **Facts:** The example uses only what the owner's resume states.
- **Rejected:** Leading with State Street, whose results need more finance background to follow; leading with Deloitte, whose bug findings are real but have no before and after; three full examples, which would make the page long again.
- **Update, 2026-12-24:** D32 replaces the round 3 design. The example stays, and its place and the Results changes are now set by D32.

## D32. The owner's Figma design replaces round 3
- **Date:** 2026-12-24
- **Status:** Being built on a separate branch. The owner sees the built version before anything goes live.
- **Decision:** The owner shared a Figma design and asked for its UI with the PM's content. Its look, components and section order replace the round 3 mockups. The final words are in [round-4-content.md](../ux-designs/round-4-content.md). The site becomes two pages: a short home page and `login-bug.html` for the made-up case.
- **D31:** The EdPlus example and its wording stay. Its place changes: it follows Results, as in the Figma design. The 2-hour card leaves Results because the example's headline says it, and the 35% AI testing agent result takes its place.
- **Kept from the first release:** 42%, 28%, the code repositories and how I report at work move into Technical details. Degrees, certifications and the film link become short lines in existing sections.
- **Case page:** The nine stages keep their concrete evidence: criteria, data, API results, code, SQL and before and after checks. One release choice remains, with nothing selected at first. The question about the biggest missing answer becomes plain text.
- **Not decided:** A resume button. Its places are marked, and nothing shows until the owner decides.
- **Reason:** The owner chose this look, and visitors who do not work in QA found the first version too dense. A short page with expanders serves both readers.
- **Rejected:** The sample copy in the design file where it was generic or differed from the brief; new sections for the content the design left out.
- **Update, 2026-12-24 (the testing gets its own tab):** The owner asked for the testing in a separate tab with a catchy name. The menu item and home card are now "See me test", and the page heading is "What you get when you hire me". The page opens with a short introduction for the person hiring, then the labelled made-up case, then the full testing toolkit, which moves there from Skills on the home page. The file name stays `login-bug.html`. Runner-up: "Why hire me". It promises reasons to hire, which are mostly on the home page, while this page shows the work.

## D33. The owner's new mock sets the "See me test" page
- **Date:** 2026-12-24
- **Status:** Reviewed. Building waits for the design review. The owner sees the built version before anything goes live.
- **Decision:** The owner sent a mock of the "See me test" page and asked for a data and a design review. It now sets that page's layout: three opening cards, a case header with three state cards, and nine stages with Back and Next. The home page keeps the Figma design (D32).
- **Content:** The mock's words stay where they are true and plain. Where they differ from the case, the case wins. The final words are in [round-4-content.md](../ux-designs/round-4-content.md), and the gaps are in [2026-12-24-mock-review-data.json](2026-12-24-mock-review-data.json).
- **Depth:** Each stage shows one takeaway and one piece of evidence. Criteria, code, SQL and notes sit behind expanders.
- **Changes to D32 for this page:** The stage 2 question returns. The release question moves from the case header to stage 8. AI ideas move into stages 3 and 4. A short closing is added after the toolkit.
- **For the owner:** Whether to keep the toolkit and the closing, which the mock does not show. The PM recommends both.
- **Reason:** The mock is easier to follow for someone hiring, and the expanders keep the proof a QA lead looks for.
- **Rejected:** Using the mock's data as drawn, because some results contradict the case; showing all evidence at once.
- **Update, 2026-12-24:** The mock's design stays. D34 replaces the made-up case with real work, so its nine stages and two questions no longer apply.

## D34. Real work replaces the made-up case
- **Date:** 2026-12-24
- **Status:** Approved by the owner on the built version (D35).
- **Decision:** The owner asked for real work with actual results on this page and chose the EdPlus example from D31. The page is now "See me work" (`see-me-work.html`). In the mock's design, it shows the problem, what I did and the result in the owner's chosen words, then five parts of the work. The made-up login case is taken off the site.
- **Menu:** The tab has no highlight, as the owner asked. "Work" becomes "Results", and the hero button becomes "See my results", so that the names do not clash.
- **Home page:** One short EdPlus feature links to the page. The full story, the EdPlus technical details and the code list appear only there.
- **Other jobs:** State Street and Deloitte stay as short lines.
- **Login case:** Its bug report and release decision are kept in [login-case-copy.md](../ux-designs/login-case-copy.md). It stays on the live site until the redesign replaces it.
- **Review gaps:** Ten gaps from the mock review existed only because of the login case. They are marked "no longer applies" in the two review files.
- **Facts:** Only what the owner's resume states. The page says the five parts are not a timeline, because the resume gives no order.
- **Reason:** Real work with results is stronger evidence for someone hiring.
- **Rejected:** Keeping the made-up case beside real work, which could blur which is which; State Street as the main story, which needs more finance background.

## D35. Go for the redesign
- **Date:** 2026-12-24
- **Decision:** Go. The new home page and "See me work" page replace the first version of the site.
- **Reason:** The owner reviewed the built site and approved replacing the live one. The release gate is met: no known bug is open, and QA recommends the release. The last full run on Windows had 378 passed, 0 failed and 16 skipped by design ([audit](../qa-audits/2026-12-24-redesign-audit.md)).
- **Owner choices:** The built version was approved with each page keeping its own look (GAP-U01), and with the toolkit and closing kept (GAP-D10).
- **Not tested:** a real phone, Safari, a screen reader, Lighthouse and the LinkedIn page itself.
- **After publishing:** QA's checks run again on GitHub, and the live files are compared with `docs/`. An S1 or S2 found there sets `go` to false until it is fixed.
