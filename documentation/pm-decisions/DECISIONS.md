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
