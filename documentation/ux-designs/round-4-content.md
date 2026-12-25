# Round 4: final copy

Date: 2026-12-24. Owner: PM. The home page's look, components and section order come from the owner's Figma design. The "See me work" page uses the design of the owner's later mock (D33) and tells a real story. This file is the source for words, and `team/BRIEF.md` is the source for facts. The live site changes only after the owner approves the built version.

**Notes for dev**
- Text marked **Technical details** sits in a closed expander. Everything else on the home page is visible.
- Notes in *italics* are instructions, not copy.
- LinkedIn: `https://www.linkedin.com/in/sakshii-patiil`. GitHub: `https://github.com/sakshii-patiil`. No disabled buttons, and no text saying links are unavailable.
- Two pages: `index.html` and `see-me-work.html`.

# Home page

*Title:* Sakshi Patil, QA automation engineer
*Description:* QA automation engineer with 3+ years of experience in finance, education and healthcare. See my results and how I work.

## 1. Header
Sakshi Patil

Results · Experience · See me work · Projects · Skills · Contact

*"See me work" opens `see-me-work.html` and looks like every other menu item: no background, colour or icon of its own. On its own page, mark it as current in the code only (`aria-current`). The others are sections on the home page. Skip link: "Skip to content". Theme button name: "Dark theme", with its on or off state.*

## 2. Hero
Small line: Quality assurance / Portfolio

**I test software before people rely on it.**

I'm Sakshi Patil, a QA automation engineer in Massachusetts with 3+ years of experience in finance, education and healthcare.

Buttons: LinkedIn · See my results

*"See my results" goes to Results. The artwork is decorative.*

*RESUME SLOT 1, undecided: a third button could go here. Show nothing until the owner decides.*

## 3. Results
| Number | Text | Source |
|---|---|---|
| 31% | fewer trade settlement defects after release | State Street |
| 35% | more efficient test creation and upkeep, with an AI testing agent | EdPlus at Arizona State University |
| 55% | more automated test coverage across core clinical modules | Deloitte |

*The 2-hour result is the headline of the next section, so it is not repeated here.*

## 4. Featured work
Small line: Featured work / EdPlus

**How a full re-test went from multiple days to 2 hours**

No critical bugs escaped into live student enrollment.

Chart: Full re-test. Multiple days. 2 hours. Not to scale.

Button: See me work

*The full story is on the other page, so the problem and the steps are not repeated here.*

## 5. Experience

### State Street
QA Automation Engineer · July 2026 to present

I check that trades and account balances are right on the screen, in the services behind it and in the database.

> **Technical details**
> - I isolated race conditions in asynchronous order routing before production, using Dynatrace and the ELK Stack during staging load runs.
> - With quantitative analysts and product owners, I turned margin calculation rules into negative and boundary API tests in Postman and REST Assured. Post-release trade settlement defects fell by 31%.
> - My PostgreSQL and Oracle SQL checks on ledger entries, FIX message payloads and end-of-day reconciliation cut manual reconciliation audit time by 42%.
> - I built a UI and API regression framework in Playwright, TypeScript and REST Assured with the Page Object Model. Smoke and API suites run on every pull request in Jenkins and GitHub Actions, with Docker and Allure reports.

### EdPlus at Arizona State University
QA Automation Engineer · November 2025 to May 2026

I tested the software students use to enroll and learn. I also designed and integrated an AI agent that suggests test cases.

Link: Read the full story *(opens `see-me-work.html`)*

### Deloitte
Software Verification Engineer · September 2022 to July 2024

I found serious session-timeout and form bugs in healthcare software before hospital rollouts.

> **Technical details**
> - I found those defects through exploratory and cross-browser testing in Chrome, Firefox and Edge.
> - My data-driven Selenium WebDriver, Java and TestNG framework expanded automated regression coverage across core clinical modules by 55%.
> - Jenkins nightly sanity and regression suites, daily failure triage and Jira defect tracking cut release sign-off delays by 28%.
> - I tested registration, billing and lab-result APIs in Postman and REST Assured, supporting HIPAA-aligned access controls. SQL checks covered demographics, claim statuses and appointment slots.

## 6. Projects

**AI-assisted test case generation**
Turns user stories into test cases, which I check against the requirements. Test design time down 40%.

**Mobile app testing**
35+ iOS and Android scenarios on 6 device setups. Found 12 display bugs that desktop testing missed.

**Cloud API testing**
Tests run automatically on every code change and send a pass or fail message.

> **Technical details** *(one expander under the three cards)*
> - **AI-assisted test case generation**, February 2026 to present. Python, Claude API, OpenAI API. Happy-path, negative, boundary and edge cases, exported as TestRail-ready CSV after human review. Edge-case coverage up 25% over hand-written suites.
> - **Mobile app testing**, August to December 2024. Appium and Python, run in CI on every build.
> - **Cloud API testing**, August to December 2024. Java, REST Assured, TestNG, AWS CodeBuild and Terraform. SNS sends pass/fail notifications, Allure presents results and S3 stores artifacts.

Link: See my public code *(goes to Code you can open on `see-me-work.html`)*

**Robotics:** I was Vice Captain and Head of Programming of a 40+ member team that placed All India Rank 5 at Robocon India 2024. [Watch my intro film](https://claude.ai/artifact/4ZnY9o9cvf4oSpex2YfQHD)

## 7. Skills
- **Automation:** Playwright, Selenium, Appium, REST Assured
- **Languages:** Python, Java, TypeScript, SQL
- **Pipelines:** Jenkins, GitHub Actions, Docker, AWS
- **AI:** Claude API, OpenAI API, prompt engineering

*One compact row under the four groups:*

**Education:** MS in Computer Engineering, Arizona State University, 2026. BE in Computer Engineering, Savitribai Phule Pune University, 2024.

**Certifications:** TestMu AI Software Testing Professional, Cisco CCNA: Introduction to Networks, Extreme Networks Associate.

Link: See my full testing toolkit *(goes to the Toolkit section of `see-me-work.html`)*

## 8. Contact
**Hiring for QA automation? Send me a message.**

Buttons: LinkedIn · GitHub

*RESUME SLOT 2, undecided: same rule as slot 1.*

## 9. Footer
Sakshi Patil · QA Automation Engineer

Back to top

# See me work page

*Design: the owner's mock. Story: the owner's real work at EdPlus. Every claim comes from the owner's resume.*

*Title:* See me work: a full re-test in 2 hours | Sakshi Patil
*Description:* How a full re-test at EdPlus went from multiple days to 2 hours, with my public code and the tools I use.

*The menu is the same as on the home page. Expanders are closed at first.*

## 1. Opening
Small line: See me work

**What you get when you hire me** *(the page's h1)*

Three cards:
1. **I automate what repeats.** Re-tests take less time.
2. **I check before release.** Code changes and urgent fixes get tested first.
3. **I look for the cause.** Engineers get evidence they can use.

Button: See how I did it *(goes to the story header)*

## 2. Label
Real work. Described without employer data, screens or code.

*Stays in view from the story header to the end of Results.*

## 3. Story header
**How a full re-test went from multiple days to 2 hours**

EdPlus at Arizona State University · QA Automation Engineer · November 2025 to May 2026

**Problem:** Students used this software to get started, register for courses and learn. A full re-test took multiple days.

**What I did:** I built automated tests for those steps and ran them in three browser engines. I also set up automatic checks on code changes and urgent fixes.

**Result:** A full re-test took 2 hours. No critical bugs escaped into live student enrollment.

| Card | Main text | Line |
|---|---|---|
| Before | Multiple days | for a full re-test |
| After | 2 hours | for a full re-test |
| Live enrollment | Zero | critical bugs escaped |

*The "After" card is the one that stands out.*

## 4. How I did it
List heading: How I did it

Under the heading: Five parts of one job, not a timeline.

1. Cover the student steps
2. Test in three browser engines
3. Check code changes
4. Use AI to help
5. Find the cause

Progress: Part 1 of 5. Buttons: Back · Next

*One part shows at a time, starting with part 1. Any part can be opened from the list. There is no Back on part 1 and no Next on part 5. Without JavaScript, all five parts show in order, and the list links to them.*

### Part 1: Cover the student steps
**I built automated tests for the steps students depend on.**

- Getting started
- Registering for courses
- Learning in the course modules

> **Technical details:** An end-to-end regression suite in Playwright, TypeScript and Python, covering student onboarding, course registration and adaptive learning modules.

### Part 2: Test in three browser engines
**The same steps have to work in different browsers, so I ran the tests in three browser engines.**

I also worked with designers to check phone and desktop layouts, and use with only a keyboard.

> **Technical details:** Chromium, Firefox and WebKit. With UI/UX designers, I verified responsive grid behavior, interactive assessment components and keyboard navigation against the design system.

### Part 3: Check code changes
**Automatic checks tested code changes before they were accepted, and urgent fixes too.**

Result: no critical bugs escaped into live student enrollment.

> **Technical details:** Playwright UI and Postman API regression checks in GitHub Actions gate pull requests and validate production hotfixes. Zero critical P1 defects escaped into live enrollment cycles.

### Part 4: Use AI to help
**I designed and integrated an AI agent that suggests unusual cases to test and helps keep tests up to date.**

Result: creating and maintaining tests became 35% more efficient.

> **Technical details:** The agent uses Python and LLM APIs. It parses user stories, generates edge-case scenarios and assists with locator maintenance when UI components change.

### Part 5: Find the cause
**I wrote down the cause of problems with the evidence, and worked with engineers to fix them.**

That included timing faults and requests that took too long.

> **Technical details:** I documented root causes, execution traces, HAR logs and test coverage metrics in Jira and Confluence. With frontend and backend engineers, I resolved race conditions and API timeouts.

## 5. Results
**At my other jobs**

- **State Street:** 31% fewer trade settlement defects after release.
- **Deloitte:** I found serious session-timeout and form bugs before hospital rollouts.

*The EdPlus results are in the story header and parts 3 and 4, so they are not repeated here.*

## 6. Code you can open
My work code stays with my employers. These public projects show how I write tests. They are separate from the jobs above.

- [agentic-test-generator](https://github.com/sakshii-patiil/agentic-test-generator): turns Gherkin/BDD feature files into parametrized PyTest cases using Claude tool calling. Python.
- [subscription-e2e](https://github.com/sakshii-patiil/subscription-e2e): Playwright and pytest suite for sign-up, Stripe test-mode payment, upgrade and cancellation. Python.
- [ad-delivery-validator](https://github.com/sakshii-patiil/ad-delivery-validator): REST Assured and TestNG contract tests for VAST/VMAP ad delivery, with a JMeter load test plan. Java.
- [data-pipeline-validator](https://github.com/sakshii-patiil/data-pipeline-validator): pytest checks for schema contracts, row-count parity and duplicate keys. Python, Snowflake.

**This site** was built with PM, UI, Dev and QA AI agents that I directed as owner. Its [QA audits](https://github.com/sakshii-patiil/sakshii-patiil.github.io/tree/main/documentation/qa-audits) and [decision log](https://github.com/sakshii-patiil/sakshii-patiil.github.io/tree/main/documentation/pm-decisions) are public, including its bug reports and release decision.

## 7. Toolkit
Small line: Tools I use

**My testing toolkit**

- **Testing:** UI, API, end-to-end, regression, smoke, sanity, exploratory, cross-browser, mobile, negative, boundary, load
- **Automation:** Playwright, Selenium, Appium, REST Assured, TestNG, Page Object Model
- **Languages:** Python, Java, TypeScript, C++, SQL
- **API and protocols:** Postman, REST, FIX
- **AI testing:** Claude API, OpenAI API, prompt engineering, AI test agents
- **Databases:** PostgreSQL, Oracle
- **Pipelines and cloud:** Jenkins, GitHub Actions, Docker, Terraform, AWS (CodeBuild, S3, SNS)
- **Tracking and reports:** Jira, Confluence, TestRail, Allure
- **Monitoring:** Dynatrace, ELK Stack, HAR logs
- **Hardware:** ESP32, Teensy, Arduino, UART, I2C, SPI, PCB testing

## 8. Closing
**Want this on your team?**

Send me a message on LinkedIn.

Buttons: LinkedIn · Back to home *(top of the home page)*

## 9. Footer
Sakshi Patil · QA Automation Engineer

Back to top
