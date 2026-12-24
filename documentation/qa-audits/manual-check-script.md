# Phone and screen reader check

For the owner. About 10 minutes, and no experience needed. It covers TC-26 and TC-32 in [the test cases](TEST-CASES.md).

A screen reader speaks the page aloud for people who cannot see it. You are checking one thing: **could someone use the page by listening only?**

## Before you start

- Best after the site is live, at https://sakshii-patiil.github.io/
- To check on your computer before that, open a terminal in the project folder and run `python -m http.server 8000 --bind 127.0.0.1 --directory docs`. Then open http://localhost:8000/. Press Ctrl+C in the terminal when you finish.
- For part 2, install NVDA, a free screen reader, from https://www.nvaccess.org/. Installing it is not part of the 10 minutes.

If something goes wrong, write down the step number and what happened. A screenshot helps for the phone.

## Part 1: phone, 4 minutes

This part needs the live site. Use your phone's normal browser.

| Step | Do this | You should see |
|---|---|---|
| 1 | Open the site | Your name, your role, and the LinkedIn and GitHub buttons. Nothing is cut off |
| 2 | Look at the yellow box, without scrolling if it fits | The words "Sample case" beside "Critical" |
| 3 | Tap Menu, then Case file | The menu closes and the case opens |
| 4 | Tap Next once | Stage 2. "Sample case." stays at the top as you scroll |
| 5 | Tap an answer, then Check my answer | A result under your answer, and a box starting "Added to DEMO-101" |
| 6 | Tap All stages, then API checks. Swipe the code block sideways | Only the code moves, not the whole page |
| 7 | Tap the half-filled circle at the top | Colours switch between light and dark, and all text is readable |
| 8 | Turn the phone sideways | Nothing overlaps or is cut off |

## Part 2: NVDA on Windows, 6 minutes

**Three keys to know:** Ctrl stops the speech. Insert+Q, then Enter, closes NVDA. If you get lost, press Ctrl+Home to return to the top of the page.

Open the site in Chrome or Firefox first. Then start NVDA with Ctrl+Alt+N, and click once on an empty part of the page.

| Step | Do this | You should hear |
|---|---|---|
| 1 | Press Ctrl+Home, then H | "Sakshi Patil" and "heading level 1" |
| 2 | Press H several more times | Section names in a sensible order: Results, Experience, State Street |
| 3 | Keep pressing H to "1. User story and Jira ticket". Then press B until you hear "Next: What the story misses", and press Enter | "2. What the story does not say" |
| 4 | Press Tab | The question "Which missing answer is the biggest risk?", then the first answer and "radio button" |
| 5 | Press Space, then Tab to "Check my answer", then Enter | The result for your answer, without moving anywhere |
| 6 | Press Shift+B until you hear "Test data", then press Enter | "4. Test data" |
| 7 | Press T to reach the table. Hold Ctrl+Alt and press the right and down arrows | "Four accounts, one job each", then each value with its column name, such as "Account" |
| 8 | Press Shift+B until you hear "Start over", then press Enter | "1. User story and Jira ticket" |

If letters such as H or B do nothing, press Esc once and try again.

Close NVDA with Insert+Q, then Enter.

**No Windows computer?** Do steps 1 to 5 on your phone. iPhone: Settings, Accessibility, VoiceOver. Android: Settings, Accessibility, TalkBack. Swipe right for the next item, and double-tap to press it. Before you switch it on, set up the accessibility shortcut on the same settings page, so you can switch it off easily.

## Send back

Copy this and fill it in:

```
Date:
Phone and browser:
Part 1, steps that failed:
NVDA version and browser:
Part 2, steps that failed:
Anything confusing or annoying to listen to:
```

Until this is done, both checks stay "Not run" in the audit.
