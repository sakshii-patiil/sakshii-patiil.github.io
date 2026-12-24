# Test cases

47 cases for the portfolio site: 34 covered by automated tests, some with an extra manual step, and 13 manual. Results are from the retest and the live site check on 2026-12-24, in Chromium, Firefox and WebKit unless a case says otherwise. Evidence and bug details are in [the audit](2026-12-24-audit.md). Steps for the phone and screen reader cases, TC-26 and TC-32, are in [the manual check script](manual-check-script.md). How to run the automated tests is in [tests/README.md](../../tests/README.md).

Requirement numbers refer to [the plan](../pm-decisions/PLAN.md). Unless a case says otherwise, start from a fresh browser profile with the home page open.

## Content and privacy

| Id | Title | Requirement | Priority | Last result |
|---|---|---|---|---|
| TC-01 | Role facts match the brief | R1 | High | Pass |
| TC-02 | Wording is no stronger than the brief | R1 | High | Pass |
| TC-03 | The sample label is present in all three places | R1 | High | Pass |
| TC-04 | The sample label stays in view | R1 | High | Pass |
| TC-05 | All sections and entries are present | R2 | High | Pass |
| TC-06 | Outbound links are the approved ones | R3 | High | Pass |
| TC-07 | Links open the right place | R3 | High | Partly run: GitHub profile, four repositories, both documentation links and film answer 200; LinkedIn not verified, it blocks automated requests |
| TC-08 | No private details in the repository | R14 | High | Pass |
| TC-09 | Images hold no text metadata | R14 | High | Pass |
| TC-10 | Search and social metadata | R15 | Medium | Pass |

**TC-01. Role facts match the brief**

- Preconditions and data: The approved brief is at hand
- Steps: Compare each employer, title, date and metric on the page with the brief
- Expected: Every value matches and sits with its own role
- Test: test_content.py: test_each_role_has_its_own_dates_and_metrics

**TC-02. Wording is no stronger than the brief**

- Preconditions and data: As TC-01
- Steps: Read every section line by line against the brief
- Expected: No claim goes further than the brief. AI work mentions human review
- Test: Manual

**TC-03. The sample label is present in all three places**

- Preconditions and data: None
- Steps: Look for the label on the hero preview, the case and the report
- Expected: The full label appears three times
- Test: test_content.py: test_sample_label_is_on_the_preview_the_case_and_the_report

**TC-04. The sample label stays in view**

- Preconditions and data: 1440x900 and 375x812
- Steps: Open the case. Choose Next through all nine stages
- Expected: A sample label is in view at every stage
- Test: test_case_file.py: test_sample_label_is_in_view_at_every_stage, test_sample_label_is_on_the_first_phone_screen

**TC-05. All sections and entries are present**

- Preconditions and data: None
- Steps: Compare the page with the plan's section list: 11 sections, 3 roles, 3 projects, 4 repositories, 2 degrees, 3 certifications
- Expected: Everything is present, in the planned order
- Test: Manual

**TC-06. Outbound links are the approved ones**

- Preconditions and data: None
- Steps: List every external link
- Expected: The set equals the approved list
- Test: test_content.py: test_outbound_links_are_exactly_the_approved_ones

**TC-07. Links open the right place**

- Preconditions and data: Internet access
- Steps: Open each external link
- Expected: Each opens the page its name describes
- Test: Manual

**TC-08. No private details in the repository**

- Preconditions and data: None
- Steps: Search every text file for phone numbers, email addresses and local file paths
- Expected: None found. Addresses at example.com are sample data
- Test: test_content.py: test_public_files_hold_no_private_details

**TC-09. Images hold no text metadata**

- Preconditions and data: None
- Steps: Read the metadata blocks of every PNG
- Expected: No text or EXIF blocks
- Test: test_content.py: test_public_images_hold_no_text_metadata

**TC-10. Search and social metadata**

- Preconditions and data: None
- Steps: Check canonical, Open Graph, Twitter card, JSON-LD and social image size
- Expected: All present and valid. The image is 1200x630
- Test: test_content.py: test_metadata

## Case file

| Id | Title | Requirement | Priority | Last result |
|---|---|---|---|---|
| TC-11 | Move through all nine stages | R10, R12 | High | Pass |
| TC-12 | Check with nothing selected | R10, R12 | High | Pass |
| TC-13 | Check every answer | R10, R12 | High | Pass |
| TC-14 | Show the answer, then Start over | R12 | High | Pass |
| TC-15 | The question does not give its answer away | R12 | Medium | Pass |
| TC-16 | Case values agree everywhere | R12 | High | Pass |
| TC-17 | The case is technically sound | R1, R12 | High | Pass |

**TC-11. Move through all nine stages**

- Preconditions and data: Scripts on
- Steps: Choose Next to stage 9, then Back to stage 1
- Expected: Each stage opens, focus moves to its heading, and one stage is marked current
- Test: test_case_file.py: test_next_and_back_visit_every_stage_and_move_focus

**TC-12. Check with nothing selected**

- Preconditions and data: Stage 2, then stage 8
- Steps: Choose Check my answer
- Expected: Choose an answer first. is shown and announced. No result appears
- Test: test_case_file.py: test_decision

**TC-13. Check every answer**

- Preconditions and data: Stage 2, then stage 8
- Steps: For each of the three answers: select it, then check
- Expected: Only that answer's result shows and is announced. A new choice clears the old result
- Test: test_case_file.py: test_decision

**TC-14. Show the answer, then Start over**

- Preconditions and data: An answer is selected
- Steps: Choose Show the answer. Choose Start over
- Expected: All three results show. Then both decisions are clear and stage 1 is open
- Test: test_case_file.py: test_decision

**TC-15. The question does not give its answer away**

- Preconditions and data: Stage 2, nothing selected
- Steps: Read the stage
- Expected: The outcome is hidden until an answer is checked or shown
- Test: test_case_file.py: test_stage_2_does_not_give_the_answer_away

**TC-16. Case values agree everywhere**

- Preconditions and data: Data: DEMO-117, session 9001, 14:02:10, 14:05:32, status 403, builds 41 and 42
- Steps: Compare the preview, stages, code, SQL and report
- Expected: The same values appear in each place
- Test: test_case_file.py: test_case_values_agree_everywhere, and manual reading

**TC-17. The case is technically sound**

- Preconditions and data: None
- Steps: Trace each rule and kept idea to a result. Ask whether each check can observe what it claims
- Expected: Every rule has a result, at a level that can prove it
- Test: Manual

## Keyboard and accessibility

| Id | Title | Requirement | Priority | Last result |
|---|---|---|---|---|
| TC-18 | Headings, landmarks and section links | R9 | High | Pass |
| TC-19 | Focus is always visible | R9 | High | Fail: BUG-13 (Firefox only, partly covered) |
| TC-20 | Answer a decision by keyboard only | R9, R10 | High | Pass |
| TC-21 | Skip link and small-screen menu | R9 | High | Pass |
| TC-22 | Target size | R9 | Medium | Pass |
| TC-23 | Text contrast in both themes | R8 | High | Pass. Lowest is 5.88:1 |
| TC-24 | Radio button contrast | R8 | Medium | Pass. Lowest is 4.64:1 |
| TC-25 | Code blocks scroll by keyboard | R10 | Medium | Pass |
| TC-26 | Screen reader pass | R9, R10 | High | Not run |

**TC-18. Headings, landmarks and section links**

- Preconditions and data: None
- Steps: Read the heading levels, landmarks and in-page links
- Expected: One h1, no skipped level, one of each main landmark, no broken link
- Test: test_accessibility.py: test_structure

**TC-19. Focus is always visible**

- Preconditions and data: 1366x625 and 375x812
- Steps: Tab through the page, then Shift+Tab back
- Expected: Every focused item is on screen, outlined, and clear of the header
- Test: test_accessibility.py: test_focus_is_always_visible, which catches fully hidden items. Partly covered items: manual

**TC-20. Answer a decision by keyboard only**

- Preconditions and data: Stage 1
- Steps: Enter on Next, Tab, Space, Down Arrow, Tab, Enter
- Expected: The outline stays visible and the result shows
- Test: test_accessibility.py: test_keyboard_only_decision

**TC-21. Skip link and small-screen menu**

- Preconditions and data: 375x812
- Steps: Use the skip link. Open the menu with Enter and close it with Escape
- Expected: Focus moves to the main content. The menu shows nine links, then closes
- Test: test_accessibility.py: test_skip_link_and_menu

**TC-22. Target size**

- Preconditions and data: 1440x900
- Steps: Measure every link, button and radio
- Expected: At least 24x24px, and main actions 44px high
- Test: test_accessibility.py: test_targets_are_at_least_24px, and manual measurement

**TC-23. Text contrast in both themes**

- Preconditions and data: Light, then dark
- Steps: Compute contrast for all visible text at every stage
- Expected: At least 4.5:1
- Test: test_accessibility.py: test_text_contrast

**TC-24. Radio button contrast**

- Preconditions and data: Stage 2, both themes
- Steps: Measure the ring of an unselected radio from a screenshot
- Expected: At least 3:1
- Test: Manual

**TC-25. Code blocks scroll by keyboard**

- Preconditions and data: 320px wide, stage 6
- Steps: Focus the code block and press Right Arrow
- Expected: The block scrolls inside itself
- Test: Manual

**TC-26. Screen reader pass**

- Preconditions and data: NVDA or VoiceOver
- Steps: Read the page, work through the case, and answer both decisions
- Expected: Stages, tables, choices and results are read in a useful order
- Test: Manual

## Layout and themes

| Id | Title | Requirement | Priority | Last result |
|---|---|---|---|---|
| TC-27 | Every stage fits every width | R6 | High | Pass |
| TC-28 | 404 and no-script layouts fit | R6, R16, R17 | Medium | Pass |
| TC-29 | Real browser zoom at 200% | R6 | Medium | Not run |
| TC-30 | Theme follows the system, then the choice | R7 | High | Pass |
| TC-31 | Reduced motion | R11 | Medium | Pass |
| TC-32 | Real phone and Safari | R6, R9 | High | Not run |

**TC-27. Every stage fits every width**

- Preconditions and data: 320, 375, 768 and 1440px, and 720x450 for 200% zoom
- Steps: Open all nine stages at each size
- Expected: No sideways page scroll and no cut-off text
- Test: test_layout.py: test_every_stage_fits

**TC-28. 404 and no-script layouts fit**

- Preconditions and data: Same sizes as TC-27
- Steps: Open a missing address, and the home page with scripts off
- Expected: No sideways page scroll and no cut-off text
- Test: test_layout.py: test_404_and_no_javascript_fit

**TC-29. Real browser zoom at 200%**

- Preconditions and data: A desktop browser, 1440px wide
- Steps: Zoom to 200% and use the page
- Expected: All content and controls still work
- Test: Manual

**TC-30. Theme follows the system, then the choice**

- Preconditions and data: System light, then dark
- Steps: Use the toggle, reload, then open a missing address
- Expected: The first visit follows the system. The choice survives the reload and applies to the 404 page
- Test: test_resilience.py: test_theme_follows_system_then_choice

**TC-31. Reduced motion**

- Preconditions and data: Reduced motion set
- Steps: Load the page and check for animation and smooth scrolling
- Expected: Neither is present
- Test: test_resilience.py: test_reduced_motion

**TC-32. Real phone and Safari**

- Preconditions and data: An iPhone or Mac, and an Android phone
- Steps: Read the page, use the menu and complete the case
- Expected: Same behaviour as in the desktop browsers
- Test: Manual

## Resilience and performance

| Id | Title | Requirement | Priority | Last result |
|---|---|---|---|---|
| TC-33 | Storage blocked | R7 | Medium | Pass |
| TC-34 | Scripts off | R17 | High | Pass |
| TC-35 | Missing address, nested | R16 | High | Pass |
| TC-36 | Requests and page weight | R13, R14 | High | Pass. 136KB, 9.0KB of script |
| TC-37 | Console is clean | R13 | High | Pass |
| TC-38 | Layout shift | R13 | Medium | Pass. 0, and 0.003 with slow fonts |
| TC-39 | Mobile Lighthouse | R13 | Medium | Not run, not installed |
| TC-40 | Print or save as PDF | Not in the plan | Low | Pass |

**TC-33. Storage blocked**

- Preconditions and data: Browser storage throws an error
- Steps: Use the theme toggle and Next
- Expected: Both work, with no script error
- Test: test_resilience.py: test_works_when_storage_is_blocked

**TC-34. Scripts off**

- Preconditions and data: JavaScript disabled
- Steps: Read the case
- Expected: All nine stages and six decision results show. There are no dead controls
- Test: test_resilience.py: test_reads_in_full_without_javascript

**TC-35. Missing address, nested**

- Preconditions and data: Data: a/missing/page
- Steps: Open the address, then choose Go to the home page
- Expected: Status 404, the site's own page, noindex, and a working link home
- Test: test_resilience.py: test_404_at_a_nested_address

**TC-36. Requests and page weight**

- Preconditions and data: Empty cache
- Steps: Load the page and list every request
- Expected: No third-party request, at most 300KB in total and 25KB of script
- Test: test_resilience.py: test_no_third_party_requests_and_light_load

**TC-37. Console is clean**

- Preconditions and data: None
- Steps: Load the page and read the console
- Expected: No message
- Test: test_resilience.py: test_console_is_clean

**TC-38. Layout shift**

- Preconditions and data: Chromium
- Steps: Load the page and total the shifts. Repeat with fonts delayed by 0.6s
- Expected: At most 0.1
- Test: test_resilience.py: test_layout_does_not_shift. Slow fonts: manual

**TC-39. Mobile Lighthouse**

- Preconditions and data: Lighthouse installed
- Steps: Run the mobile audit
- Expected: Performance at least 90, accessibility and SEO at least 95
- Test: Manual

**TC-40. Print or save as PDF**

- Preconditions and data: Scripts on
- Steps: Print the page
- Expected: All nine stages are printed
- Test: test_case_file.py: test_print_shows_the_whole_case_without_controls, and a PDF checked by eye

## Workflows and daily update

| Id | Title | Requirement | Priority | Last result |
|---|---|---|---|---|
| TC-41 | Workflow permissions and untrusted text | R21, R14 | High | Pass |
| TC-42 | Publishing waits for checks and the first go | R21 | High | Pass, in simulation and on GitHub |
| TC-43 | Daily update on a day without work | R20 | High | Pass |
| TC-44 | Daily update keeps notes and neutralises titles | R20, R14 | High | Pass |
| TC-45 | Daily update content | R20 | Medium | Pass |
| TC-46 | Documents match the site and link correctly | R20 | Medium | Pass |
| TC-47 | Workflows on GitHub | R21 | High | Partly run: [51663861301](https://github.com/sakshii-patiil/sakshii-patiil.github.io/actions/runs/51663861301) failed on tool setup; [51664090473](https://github.com/sakshii-patiil/sakshii-patiil.github.io/actions/runs/51664090473) passed with publishing held; [51664489938](https://github.com/sakshii-patiil/sakshii-patiil.github.io/actions/runs/51664489938) failed on purpose for one wrong number; [51664591626](https://github.com/sakshii-patiil/sakshii-patiil.github.io/actions/runs/51664591626) published. Daily update passed when started by hand; its schedule is not yet seen |

**TC-41. Workflow permissions and untrusted text**

- Preconditions and data: None
- Steps: Read both workflows for permissions, secrets, pinned actions and untrusted values in shell steps
- Expected: Least permissions, no stored secret, pinned actions, no injection
- Test: Manual

**TC-42. Publishing waits for checks and the first go**

- Preconditions and data: None
- Steps: Read the deploy conditions. Run scripts/release_go.py with a missing file, go false, malformed JSON, no date, and a valid file
- Expected: Only the valid file gives a go. A failed check also blocks publishing
- Test: scripts/tests/test_release_go.py, and manual run

**TC-43. Daily update on a day without work**

- Preconditions and data: A test API with no commits or issues
- Steps: Run the script twice for the same evening
- Expected: The entry says no work was recorded. The second run changes nothing
- Test: scripts/tests/test_daily_update.py, and manual run

**TC-44. Daily update keeps notes and neutralises titles**

- Preconditions and data: A note added by hand. Data: a commit title with a mention, HTML and a shell command
- Steps: Run the script again
- Expected: The note is kept. The title is shown as inline code
- Test: scripts/tests/test_daily_update.py, and manual run

**TC-45. Daily update content**

- Preconditions and data: A test API with one issue still open
- Steps: Run the script and compare the entry with the plan
- Expected: Work done, decisions, open bugs and next steps
- Test: scripts/tests/test_daily_update.py, and manual run

**TC-46. Documents match the site and link correctly**

- Preconditions and data: None
- Steps: Follow local links and compare statements with the files
- Expected: No broken link and no outdated statement
- Test: Manual

**TC-47. Workflows on GitHub**

- Preconditions and data: Code pushed
- Steps: Run the checks on Ubuntu, a failing change, a deployment and the schedule
- Expected: Checks pass, the failing change is blocked, the live site matches docs/
- Test: Manual
