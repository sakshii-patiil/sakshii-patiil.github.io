# Phone and screen reader check

For the owner. About 10 minutes, and no experience needed. It covers TC-26 and TC-32 in [the test cases](TEST-CASES.md).

A screen reader speaks the page aloud for people who cannot see it. You are checking one thing: **could someone use the page by listening only?**

## Before you start

- This is for the redesign, so do it after the redesign is live, at https://sakshii-patiil.github.io/
- To check on your computer before that, open a terminal in the project folder and run `python -m http.server 8000 --bind 127.0.0.1 --directory docs`. Then open http://localhost:8000/. Press Ctrl+C in the terminal when you finish.
- For part 2, install NVDA, a free screen reader, from https://www.nvaccess.org/. Installing it is not part of the 10 minutes.

If something goes wrong, write down the step number and what happened. A screenshot helps for the phone.

## Part 1: phone, 4 minutes

This part needs the live site. Use your phone's normal browser.

| Step | Do this | You should see |
|---|---|---|
| 1 | Open the site | Your name, "I test software before people rely on it.", and two buttons. Nothing is cut off |
| 2 | Open the menu at the top, then tap See me work | The menu item looks like the others. The page "What you get when you hire me" opens |
| 3 | Tap See how I did it | The story opens. The yellow "Real work" bar stays at the top as you scroll |
| 4 | Scroll to How I did it and tap Next | Part 2, with its title in view |
| 5 | Tap the "Part 2 of 5" bar, then Find the cause | The list closes and part 5 opens |
| 6 | Tap Technical details | More text opens below it |
| 7 | Tap the moon at the top | Colours switch between light and dark, and all text is readable |
| 8 | Turn the phone sideways | Nothing overlaps or is cut off |
| 9 | At the end of the page, tap Back to home | The top of the home page opens |

## Part 2: NVDA on Windows, 6 minutes

**Three keys to know:** Ctrl stops the speech. Insert+Q, then Enter, closes NVDA. If you get lost, press Ctrl+Home to return to the top of the page.

Open the site in Chrome or Firefox first. Then start NVDA with Ctrl+Alt+N, and click once on an empty part of the page.

| Step | Do this | You should hear |
|---|---|---|
| 1 | Press Ctrl+Home, then H | "I test software before people rely on it." and "heading level 1" |
| 2 | Press H several more times | Section names in a sensible order: the EdPlus story, Experience, State Street |
| 3 | Press Insert+F7, choose See me work in the list of links, and press Enter | The new page title, starting "See me work" |
| 4 | Press H until you hear "Part 1: Cover the student steps" | The title, then "heading level 3" |
| 5 | Press K until you hear "Next", then press Enter | "Part 2: Test in three browser engines" |
| 6 | Press Tab to "Technical details", then press Enter | "Expanded" |
| 7 | Press Shift+H until you hear "How I did it". Then press K through the list | Five part names. The open part is announced as the current step |

If letters such as H or K do nothing, press Esc once and try again.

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
