# Login case copy (not used on the site)

Kept for the record. This made-up login bug was written for an earlier version of the second page and was replaced by real work. It includes the worked bug report and the release decision. The product, accounts, tickets and results are made up.

### 2. Label
Sample case. The product, accounts, tickets and results are made up. No AI runs on this page.

*Stays in view from the case header to the end of the bug report. It stops before the Toolkit, which is real. Small screens may shorten the part that stays in view to "Sample case, made up".*

### 3. Case header
**Locked account can still sign in through the login API**

DEMO-117 · Severity: Critical · Build 41 on hold

| Card | State | Line |
|---|---|---|
| Page | Locked | The page shows the locked message. |
| API | Signed in | The login API returns 200 and a session. |
| Database | Locked, with a new session | The lock is saved. Session 9001 was created after it. |

*The API card is the one that stands out.*

### 4. Investigation stages
List heading: Investigation stages

1. User story and Jira ticket
2. What the story doesn't say
3. Test plan
4. Test data
5. Exploratory testing
6. API testing with REST Assured
7. Database checks
8. Reporting
9. Automation

Progress: Stage 1 of 9. Buttons: Back · Next

*One stage shows at a time, starting with stage 1. Any stage can be opened from the list. There is no Back on stage 1 and no Next on stage 9. Without JavaScript, all nine stages show in order, and the list links to them.*

#### Stage 1: User story and Jira ticket
Ticket: DEMO-101, High

**"As an account holder, I want my account locked after repeated failed sign-ins, so that nobody can keep guessing my password."**

> **Expander: Acceptance criteria**
> 1. A correct email and password sign the user in.
> 2. A wrong password shows "Email or password is incorrect."
> 3. After 5 failed attempts in a row, the account is locked.
> 4. A locked user sees "Your account is locked. Reset your password to unlock it."

#### Stage 2: What the story doesn't say
**The criteria are clear. The risk is in what they leave out.**

Question: Which missing answer is the biggest risk?

| Choice | Answer shown after choosing |
|---|---|
| Does a successful sign-in reset the count? | Worth asking. A wrong answer locks real users too early, but it is visible and recoverable. |
| Where is the lock enforced: the page or the server? | **Correct.** If only the page enforces it, anyone who calls the API goes around it. |
| Does the locked message reveal that an account exists? | A real exposure, but it does not let anyone in. Raise it separately. |

*Nothing is selected or marked at first. A choice shows its own answer, and visitors can choose again. Without JavaScript, all three answers show as text.*

> **Expander: What I added to the story before testing**
> - A successful sign-in resets the count.
> - Criterion 5: the login API refuses a locked account with the same reply for a right or wrong password, and creates no session.
>
> Still open: do existing sessions end when the account locks?

#### Stage 3: Test plan
**Risks, highest first: lock bypass, wrong lock count, a locked user cannot recover.**

AI drafts with my verdicts:

| Verdict | AI draft | Why |
|---|---|---|
| Keep | Try 4, 5 and 6 failed attempts. | It covers both sides of the limit. |
| Change | Use the correct password on a locked account and check the locked message on the page. | The page alone proves little, so I add the API and database. |
| Reject | Check that the account unlocks after 30 minutes. | The story has no such rule. |

> **Expander: Coverage and exit**
> - **Lock bypass:** check the API and the database.
> - **Wrong lock count:** try the 4th, 5th and 6th attempt.
> - **Recovery:** check that a password reset unlocks the account.
> - **Done when:** all five criteria pass at the right level, and no critical bug is open.
> - **Not covered:** load, and attacks spread across many accounts.

#### Stage 4: Test data
**Four accounts, one job each.**

| Account | Starts as | Used for |
|---|---|---|
| Ana | Active | Normal sign-in |
| Ben | 4 failed attempts | The 5th failure |
| Cora | Active | Lock through the page, then check the API and database |
| Dan | Already locked | Wrong password while locked |

> **Expander: Setup details**
> - Ana is 101, ana@example.com. Ben is 102, ben@example.com. Cora is 103, cora@example.com. Dan is 104, dan@example.com.
> - Setup generates the passwords. They never appear in a test or report.
> - AI draft rejected: reuse one locked account in every test. Parallel tests would change each other's data.

#### Stage 5: Exploratory testing
**The page stops the sign-in itself. So what does the API do without the page?**

The clue, in the network panel after a reload and the correct password:

| Call | Seen |
|---|---|
| `POST /api/lock-status` | Called |
| `POST /api/login` | No call |

> **Expander: Session notes**
> - Goal: find out where the lock really lives.
> - Cora's 5th wrong password at 14:02:10 shows the locked message.
> - After a reload, the correct password still shows it.

#### Stage 6: API testing with REST Assured
**On build 41, the login API lets a locked account in.**

| Account and password | Expected | Actual | Result |
|---|---|---|---|
| Ana, active, correct | 200 and a session | 200 and a session | Pass |
| Ben, 5th wrong password | 401, then locked | 401, then locked | Pass |
| Cora, locked, correct | 403 and no session | 200 and a session | Fail, critical |
| Dan, already locked, wrong | 403 and no session | 401 | Fail |

*Cora's row stands out.*

> **Expander: The check that caught it**
>
> ```java
> given()
>   .contentType(ContentType.JSON)
>   .body(Map.of("email", "cora@example.com",
>                "password", validPassword))
> .when()
>   .post("/api/login")
> .then()
>   .statusCode(403)
>   .body("code", equalTo("ACCOUNT_LOCKED"))
>   .body("sessionToken", nullValue());
> ```
>
> `Expected status code <403> but was <200>.`

#### Stage 7: Database checks
**The lock is saved correctly. The login API never reads it.**

Timeline: Account locked, 14:02:10. New session 9001 created, 14:05:32.

> **Expander: The query and the row it returned**
>
> ```sql
> SELECT u.id, u.is_locked, u.locked_at,
>        s.id AS session_id, s.created_at
> FROM users u
> LEFT JOIN sessions s
>   ON s.user_id = u.id
>   AND s.created_at > u.locked_at
> WHERE u.email = 'cora@example.com';
> ```
>
> | id | is_locked | locked_at | session_id | created_at |
> |---|---|---|---|---|
> | 103 | true | 14:02:10 | 9001 | 14:05:32 |
>
> Expected: no session after the lock. This rules out a display fault or a failed save.

#### Stage 8: Reporting
**Release or hold?** *(the question for this stage)*

| Choice | Answer shown after choosing |
|---|---|
| Release: the page shows the lock | Not safe. The lock is there to stop attackers, and they do not need the page. |
| Release now and fix it later | Reasonable for a bug with a workaround. This has none, and criterion 5 fails. |
| Hold until the API refuses locked accounts and the fix is verified | **My call.** The cost is a later release. The fix is in one place and the retest is focused. |

*Same rules as stage 2. "My call" shows only after a choice, never in the choice text.*

> **Expander: If the date cannot move**
> Ship without the lockout feature, and do not announce it.

Link: Read the full bug report

#### Stage 9: Automation
**Build 42 checks the lock on the server before it creates a session. Release decision: go.**

| Check | Level | Build 41 | Build 42 |
|---|---|---|---|
| Locked, correct password: 403 and no new session | REST Assured and SQL | Fail | Pass |
| Locked, wrong password: the same 403 reply | REST Assured | Fail | Pass |
| 4th failure leaves the account open, 5th locks it | REST Assured and SQL | Pass | Pass |
| Successful sign-in resets the count | REST Assured and SQL | Pass | Pass |
| Password reset unlocks the account | REST Assured and SQL | Pass | Pass |
| Locked message appears | Playwright | Pass | Pass |

> **Expander: Why these checks, and what is still open**
> - The API checks run on every pull request, because that is where the rule lives. One page test is enough for the message.
> - Open with the product owner: whether existing sessions should end at lock, and whether the message reveals that an account exists.
> - Any other route that creates a session needs the same check.

### 5. Full bug report
Small line: Made-up bug report

**Full bug report**

| Field | Text |
|---|---|
| Summary | DEMO-117: Locked account can still sign in through the login API. Linked to story DEMO-101. |
| Severity | Critical |
| Impact | The lock can be bypassed, so password guessing can continue. |
| Steps | 1. Enter a wrong password for cora@example.com 5 times on the login page. 2. Send `POST /api/login` with `validPassword`. 3. Look for a session created after `locked_at`. |
| Expected | 403 `ACCOUNT_LOCKED`, and no session. |
| Actual | 200 and a session, on build 41. |
| Evidence | Page: locked at 14:02:10. API: 200 and a session. Database: session 9001 at 14:05:32. |
| Decision | Hold build 41. Go for build 42. |

> **Expander: Cause, fix and prevention**
>
> | Field | Text |
> |---|---|
> | Cause | The lock is saved correctly, and the login API never reads it. |
> | Fix | Build 42: the login API checks the lock on the server before it creates a session. |
> | Verification | On build 42, a locked account gets the same 403 reply for a right or wrong password, and no new session appears in the database. |
> | Open risk | Existing sessions may outlive the lock. The message may reveal that an account exists. Any other route that creates a session needs the same check. |
> | Prevention | Ask "Where is this rule enforced?" in story review, and run the locked-account API check on every pull request. |
