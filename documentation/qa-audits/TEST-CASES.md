# Test cases

66 cases for the two-page site in [the plan](../pm-decisions/PLAN.md): 55 covered by automated tests, some with an extra manual step, and 11 manual.

**Last results are from the redesign round of 2026-12-24.** See [the audit](2026-12-24-redesign-audit.md). The workflow and daily update cases did not change, so they keep their earlier results.

How to run the automated tests is in [tests/README.md](../../tests/README.md). They run in Chromium, Firefox and WebKit unless a case says otherwise. Requirement numbers refer to the plan. Unless a case says otherwise, start from a fresh browser profile with the home page open. "Work page" means `see-me-work.html`, called "See me work" in the menu.

## Content and privacy

| Id | Title | Requirement | Priority | Last result |
|---|---|---|---|---|
| TC-01 | Role facts match the brief | R1 | High | Pass |
| TC-02 | Wording is no stronger than the brief | R1 | High | Pass |
| TC-04 | The label stays in view through the story only | R1 | High | Pass |
| TC-05 | Both pages have the approved words, in order | R2 | High | Pass |
| TC-06 | Outbound links are the approved ones | R3 | High | Pass |
| TC-07 | Links open the right place | R3 | High | Pass. The profile link was opened in a real browser on 2026-12-26 |
| TC-48 | LinkedIn and GitHub are real links | R3 | High | Pass |
| TC-49 | Links inside the site have a target | R3, R16, R18 | High | Pass |
| TC-50 | Links to the first version still lead somewhere | R3 | Medium | Pass |
| TC-51 | The home page is short | R2 | High | Pass |
| TC-52 | Every number is an approved fact | R1, R12 | High | Pass |
| TC-53 | The toolkit lists every skill in the brief | R2 | Medium | Pass |
| TC-62 | Jargon from the mock is gone | R1, R2 | High | Pass |
| TC-08 | No private details in the repository | R14 | High | Pass |
| TC-09 | Images hold no text metadata | R14 | High | Pass |
| TC-10 | Search and social metadata | R15 | Medium | Pass |
| TC-75 | Every internal link lands where it says | R3 | High | Pass |
| TC-76 | Back to home and the name open the top of the home page (BUG-15) | R3 | High | Pass |
| TC-77 | Home page links lead to the right section of the work page (BUG-16) | R3 | High | Pass |
| TC-78 | Nothing of the login case is left | D34 | High | Pass |
| TC-79 | The EdPlus story matches the brief | R1, D34 | High | Pass |

**TC-01. Role facts match the brief**

- Preconditions and data: The approved brief is at hand
- Steps: Compare each employer, title, date and result in Experience with the brief
- Expected: Every value matches and sits with its own role. State Street 31% and 42%, EdPlus 35%, Deloitte 28% and 55%
- Test: test_content.py: test_each_role_has_its_own_dates_and_results

**TC-02. Wording is no stronger than the brief**

- Preconditions and data: As TC-01
- Steps: Read both pages line by line against the brief, with every expander open
- Expected: No claim goes further than the brief. AI work mentions human review
- Test: Manual

**TC-04. The label stays in view through the story only**

- Preconditions and data: Work page at 1440x900, 768x1024 and 375x812
- Steps: Open all five parts, open the details, and look at the start and end of each. Go on to Results, then Code you can open
- Expected: "Real work. Described without employer data, screens or code." is in view from the parts to the end of Results, and never covers the public code
- Test: test_work_page.py: test_label_stays_through_the_story_only

**TC-05. Both pages have the approved words, in order**

- Preconditions and data: [The approved copy](../ux-designs/round-4-content.md)
- Steps: Compare each page with the copy, with every expander open
- Expected: Every section and sentence is there, in order. The words "Not to scale" are left out.
- Test: test_content.py: test_page_has_the_approved_words_in_order

**TC-06. Outbound links are the approved ones**

- Preconditions and data: None
- Steps: List every external link on both pages
- Expected: Exactly the approved addresses for each page
- Test: test_content.py: test_outbound_links_are_exactly_the_approved_ones

**TC-07. Links open the right place**

- Preconditions and data: Internet access. Repeat after publishing
- Steps: Open each external link
- Expected: Each opens the page its name describes
- Test: Manual. LinkedIn blocks automated requests, so a person opens it

**TC-48. LinkedIn and GitHub are real links**

- Preconditions and data: None
- Steps: Check LinkedIn in the hero, in Contact and in the closing of the work page, and GitHub in Contact
- Expected: Each has the exact address and is not disabled
- Test: test_content.py: test_contact_links_are_real_links

**TC-49. Links inside the site have a target**

- Preconditions and data: None
- Steps: Read every link between and within the home, work and 404 pages
- Expected: Every page and section exists. Addresses in the two pages are relative
- Test: test_content.py: test_links_inside_the_site_lead_somewhere, test_addresses_in_both_pages_are_relative

**TC-50. Links to the first version still lead somewhere**

- Preconditions and data: Data: #case, #reporting, #ai, #background, #robotics, #results, #experience, #projects, #contact
- Steps: Open the home page with each old section link
- Expected: The visitor lands on a section that exists, on either page
- Test: test_content.py: test_links_to_the_first_version_still_lead_somewhere

**TC-51. The home page is short**

- Preconditions and data: Expanders closed, 1440px wide
- Steps: Count the visible words
- Expected: At most 480, without the hidden skip link
- Test: test_content.py: test_home_page_is_short

**TC-52. Every number is an approved fact**

- Preconditions and data: The brief
- Steps: List every number on both pages, details included
- Expected: Only numbers that the brief supports, and all expected results are there. 88% and "Not to scale" appear nowhere
- Test: test_content.py: test_every_number_is_an_approved_fact

**TC-53. The toolkit lists every skill in the brief**

- Preconditions and data: The skills list in the brief
- Steps: Compare the toolkit with the list
- Expected: Nothing is missing
- Test: test_content.py: test_toolkit_lists_every_skill_in_the_brief

**TC-62. Jargon from the mock is gone**

- Preconditions and data: [The data gaps](../pm-decisions/2026-12-24-mock-review-data.json), GAP-D06
- Steps: Search the work page for each label
- Expected: None is there
- Test: test_content.py: test_jargon_from_the_mock_is_gone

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
- Steps: Check title, description, canonical address, Open Graph and Twitter card on both pages, then the sitemap, person data and social image
- Expected: Each page has its own approved title and description. The sitemap lists both. The image is 1200x630
- Test: test_content.py: test_metadata, test_person_data_and_social_image

**TC-75. Every internal link lands where it says**

- Preconditions and data: Both pages at 1440 and 375px
- Steps: Click every link inside the site, from the bottom of the page
- Expected: The right page opens at the right section, or at the top
- Test: test_content.py: test_every_internal_link_lands_where_it_says

**TC-76. Back to home and the name open the top of the home page (BUG-15)**

- Preconditions and data: Work page
- Steps: Click Back to home, then the name in the header. Look at the footer
- Expected: Both open the top of the home page. The footer says "Back to top"
- Test: test_content.py: test_back_to_home_and_the_name_open_the_top_of_the_home_page

**TC-77. Home page links lead to the right section of the work page (BUG-16)**

- Preconditions and data: Home page
- Steps: Click See my full testing toolkit, See my public code and Read the full story
- Expected: Toolkit, Code you can open, and the top of the page
- Test: test_content.py: test_home_page_leads_to_the_right_place_on_the_work_page

**TC-78. Nothing of the login case is left**

- Preconditions and data: None
- Steps: Search every page, style and script, the sitemap and robots.txt for the case's words and values, and open its old address
- Expected: Nothing is found. The old address answers 404
- Test: test_content.py: test_nothing_of_the_login_case_is_left

**TC-79. The EdPlus story matches the brief**

- Preconditions and data: The brief
- Steps: Compare the story and the five parts with the EdPlus entry
- Expected: Every fact matches: multiple days to 2 hours, three browser engines, zero critical P1 defects, 35%
- Test: test_content.py: test_edplus_story_matches_the_brief. Other sentences: read by hand

## See me work

| Id | Title | Requirement | Priority | Last result |
|---|---|---|---|---|
| TC-11 | Move through the parts with Back and Next | R10, R12 | High | Pass |
| TC-63 | The first visit starts at part 1 | R12 | High | Pass |
| TC-64 | The list opens any part | R10, R12 | High | Pass |
| TC-65 | The list of parts on a phone | R6, R12 | High | Pass |
| TC-66 | Part links, reload and the browser's Back button | R3, R12 | High | Pass |
| TC-73 | Other links leave the parts alone | R3, R12 | Medium | Pass |
| TC-67 | Each part has its title, one takeaway and closed details | R2, R12, D34 | High | Pass |
| TC-80 | Reload straight after opening a part link (BUG-17) | R12 | Low | Pass |

**TC-11. Move through the parts with Back and Next**

- Preconditions and data: Work page
- Steps: Choose Next to part 5, then Back to part 1
- Expected: One part shows at a time, with "Part n of 5". Focus moves to its title. No Back on part 1 and no Next on part 5
- Test: test_work_page.py: test_back_and_next_visit_every_part

**TC-63. The first visit starts at part 1**

- Preconditions and data: Work page, no section in the address
- Steps: Open the page
- Expected: Part 1 shows. The page does not scroll and nothing takes focus
- Test: test_work_page.py: test_first_visit_starts_at_part_1_and_takes_no_focus

**TC-64. The list opens any part**

- Preconditions and data: Work page
- Steps: Choose parts from the list in any order, and part 1 twice
- Expected: Each time that part shows and its title gets focus
- Test: test_work_page.py: test_part_list_opens_any_part

**TC-65. The list of parts on a phone**

- Preconditions and data: Work page at 375x812
- Steps: Open the "Part 1 of 5" bar and choose part 5
- Expected: The list starts closed, and closes after a choice. The bar then says "Part 5 of 5"
- Test: test_work_page.py: test_part_list_on_a_phone

**TC-66. Part links, reload and the browser's Back button**

- Preconditions and data: The link of part 4
- Steps: Open the link, choose Next, use the browser's Back and Forward, then reload
- Expected: The right part shows each time
- Test: test_work_page.py: test_part_links_and_browser_back

**TC-73. Other links leave the parts alone**

- Preconditions and data: Data: #toolkit
- Steps: At part 2, follow a link to the toolkit. Then open a link to the toolkit directly
- Expected: Part 2 stays open. The direct link leads to the toolkit, with part 1 open
- Test: test_work_page.py: test_other_links_leave_the_parts_alone

**TC-67. Each part has its title, one takeaway and closed details**

- Preconditions and data: Work page
- Steps: Read each of the five parts without opening anything
- Expected: The approved title and takeaway show once. Titles have the same size
- Test: test_work_page.py: test_each_part_has_its_title_takeaway_and_one_closed_expander

**TC-80. Reload straight after opening a part link (BUG-17)**

- Preconditions and data: WebKit, 1366x625, the link of part 4
- Steps: Open the link and reload at once
- Expected: The page shows part 4
- Test: test_work_page.py: test_quick_reload_stays_at_the_part

## Keyboard and accessibility

| Id | Title | Requirement | Priority | Last result |
|---|---|---|---|---|
| TC-18 | Headings and landmarks | R9 | High | Pass |
| TC-19 | Focus is visible on every control | R8, R9 | High | Pass |
| TC-55 | A focused item is not partly covered (BUG-13) | R9 | High | Pass |
| TC-69 | An opened part's title is not covered | R9 | High | Pass |
| TC-20 | Use the parts by keyboard only | R9, R10 | High | Pass |
| TC-70 | Screen reader names | R9, R10 | High | Pass |
| TC-71 | The header is the same on both pages | R4 | Medium | Pass |
| TC-21 | Skip link and small-screen menu | R9 | High | Pass |
| TC-56 | See me work has no highlight | R4, R9, D34 | High | Pass |
| TC-22 | Target size | R9 | Medium | Pass |
| TC-23 | Text contrast in both themes | R8 | High | Pass |
| TC-26 | Screen reader pass | R9, R10 | High | Not run |

**TC-18. Headings and landmarks**

- Preconditions and data: All three pages
- Steps: Read the heading levels, landmarks, language and ids
- Expected: One h1, no skipped level, one of each main landmark, no id used twice
- Test: test_accessibility.py: test_structure

**TC-19. Focus is visible on every control**

- Preconditions and data: All three pages, both themes, 1366x625
- Steps: Tab to the end, then Shift+Tab back
- Expected: Every focused item is outlined at 3:1 or more, and never fully hidden
- Test: test_accessibility.py: test_every_control_shows_focus

**TC-55. A focused item is not partly covered (BUG-13)**

- Preconditions and data: Both pages at 1366x625 and 375x812, with parts 1, 2 and 5 and their details open
- Steps: Tab to the end, then Shift+Tab back
- Expected: The whole item is in view, clear of the label
- Test: test_accessibility.py: test_focused_item_is_not_partly_covered

**TC-69. An opened part's title is not covered**

- Preconditions and data: Work page at 1366x625 and 375x812
- Steps: Open every part from the list
- Expected: The title that gets focus is fully in view, clear of the label
- Test: test_accessibility.py: test_opened_part_title_is_not_covered

**TC-20. Use the parts by keyboard only**

- Preconditions and data: Work page
- Steps: Enter on Next, Enter and Space on the details, Enter on Back
- Expected: Each works, and focus is never lost
- Test: test_accessibility.py: test_keyboard_only

**TC-70. Screen reader names**

- Preconditions and data: Work page
- Steps: Read the names of the list and the parts
- Expected: The list is a named navigation and marks the current part. Each part is named by its title
- Test: test_accessibility.py: test_screen_reader_names

**TC-71. The header is the same on both pages**

- Preconditions and data: 320, 1024 and 1440px
- Steps: Compare the two headers
- Expected: Same links and height, on one line
- Test: test_accessibility.py: test_header_is_the_same_on_both_pages

**TC-21. Skip link and small-screen menu**

- Preconditions and data: Both pages at 375x812
- Steps: Use the skip link. Open the menu with Enter, close it with Escape, then follow a link in it
- Expected: The skip link appears on focus and leads to the main content. The menu shows six links, and closes each time
- Test: test_accessibility.py: test_skip_link_and_menu

**TC-56. See me work has no highlight**

- Preconditions and data: All three pages, desktop menu and phone menu
- Steps: Compare the style of the six menu items, then read the code
- Expected: All six look the same, with no icon. "See me work" is marked as current in the code, on its own page only
- Test: test_accessibility.py: test_see_me_work_looks_like_every_other_menu_item

**TC-22. Target size**

- Preconditions and data: All three pages at 375 and 1440px, expanders open
- Steps: Measure every link, button, expander and choice
- Expected: Controls are at least 44px high. A link in a sentence has a line of at least 24px
- Test: test_accessibility.py: test_target_size

**TC-23. Text contrast in both themes**

- Preconditions and data: All three pages, light then dark, every part and detail open
- Steps: Compute contrast for all visible text
- Expected: At least 4.5:1
- Test: test_accessibility.py: test_text_contrast

**TC-26. Screen reader pass**

- Preconditions and data: NVDA or VoiceOver
- Steps: Follow [the script](manual-check-script.md)
- Expected: Titles, parts and details are read in a useful order
- Test: Manual

## Layout and themes

| Id | Title | Requirement | Priority | Last result |
|---|---|---|---|---|
| TC-59 | The build matches the owner's designs | R4, R5 | High | Pass, by eye |
| TC-72 | The owner decides the open design choices | GAP-D10, GAP-U01 | High | Waiting for a recorded decision |
| TC-27 | Every page fits every width | R6 | High | Pass |
| TC-28 | Pages fit without scripts | R6, R17 | Medium | Pass |
| TC-60 | The label does not fill a very low window | R6, R9 | Medium | Pass |
| TC-29 | Real browser zoom and larger text | R6 | Medium | Not run |
| TC-30 | One theme choice for every page | R7 | High | Pass |
| TC-61 | No flash of the wrong theme | R7 | Medium | Pass |
| TC-31 | Nothing moves | R11 | Medium | Pass |
| TC-32 | Real phone and Safari | R6, R9 | High | Not run |

**TC-59. The build matches the owner's designs**

- Preconditions and data: The Figma design for the home page, the owner's mock for the work page, and the intended differences in [DESIGN.md](../ux-designs/DESIGN.md) and [the design gaps](../ux-designs/2026-12-24-mock-review-design.json)
- Steps: Compare both pages section by section at 1440 and 375px, in both themes
- Expected: No difference that the lists do not name. One yellow for Next, coral only for problems, and the API card stands out most
- Test: Manual

**TC-72. The owner decides the open design choices**

- Preconditions and data: The built pages
- Steps: The owner reviews the toolkit, the closing, and the two looks side by side
- Expected: Each choice is recorded as a decision before publishing
- Test: Manual, by the owner

**TC-27. Every page fits every width**

- Preconditions and data: All three pages at 320, 375, 768, 1024 and 1440px, 720x450 for 200% zoom and 320x256 for 400%
- Steps: Look at each page as opened, at every part, and with everything open
- Expected: No sideways page scroll and no cut-off text
- Test: test_layout.py: test_page_fits, test_open_menu_fits_a_small_phone

**TC-28. Pages fit without scripts**

- Preconditions and data: Both pages at 320 and 1440px, scripts off
- Steps: Open each page
- Expected: No sideways page scroll and no cut-off text
- Test: test_layout.py: test_page_fits_without_javascript

**TC-60. The label does not fill a very low window**

- Preconditions and data: Work page at 640x400
- Steps: Check whether the label stays in place
- Expected: It scrolls with the page
- Test: test_work_page.py: test_label_scrolls_away_in_a_very_low_window

**TC-29. Real browser zoom and larger text**

- Preconditions and data: A desktop browser, 1440px wide
- Steps: Zoom to 200% and 400%, then set the browser's text size to 200%
- Expected: All content and controls still work
- Test: Manual

**TC-30. One theme choice for every page**

- Preconditions and data: System light, then dark. Start on the home page, then on the work page
- Steps: Use the theme button, then open all three pages
- Expected: The first visit follows the system. The choice applies to every page
- Test: test_resilience.py: test_theme_follows_system_then_choice_on_every_page

**TC-61. No flash of the wrong theme**

- Preconditions and data: System light, stored choice dark
- Steps: Open each page and read the theme when the body starts to load
- Expected: The stored theme is already set
- Test: test_resilience.py: test_stored_theme_is_set_before_the_page_shows

**TC-31. Nothing moves**

- Preconditions and data: Both pages, with no reduced-motion setting
- Steps: Check for animation and smooth scrolling
- Expected: Neither is present
- Test: test_resilience.py: test_nothing_moves

**TC-32. Real phone and Safari**

- Preconditions and data: An iPhone or Mac, and an Android phone
- Steps: Read both pages, use the menu and move through the parts
- Expected: Same behaviour as in the desktop browsers
- Test: Manual

## Resilience and performance

| Id | Title | Requirement | Priority | Last result |
|---|---|---|---|---|
| TC-33 | Storage blocked | R7 | Medium | Pass |
| TC-34 | Scripts off | R17 | High | Pass |
| TC-35 | Missing address, nested | R16 | High | Pass |
| TC-36 | Requests and page weight | R13, R14 | High | Pass |
| TC-37 | Console is clean | R13 | High | Pass |
| TC-38 | Layout shift | R13 | Medium | Pass |
| TC-39 | Mobile Lighthouse | R13 | Medium | Not run |
| TC-40 | Print or save as PDF | DESIGN.md | Low | Pass |

**TC-33. Storage blocked**

- Preconditions and data: Work page. Browser storage throws an error
- Steps: Use the theme button and Next
- Expected: Both work, with no script error
- Test: test_resilience.py: test_works_when_storage_is_blocked

**TC-34. Scripts off**

- Preconditions and data: JavaScript disabled, both pages
- Steps: Read each page and open the details
- Expected: All five parts show, the list links to them, details open, and there are no dead controls
- Test: test_resilience.py: test_reads_in_full_without_javascript

**TC-35. Missing address, nested**

- Preconditions and data: Data: a/missing/page
- Steps: Open the address, then follow the first link
- Expected: Status 404, the site's own page, noindex, and working links to both pages
- Test: test_resilience.py: test_404_at_a_nested_address

**TC-36. Requests and page weight**

- Preconditions and data: All three pages, empty cache
- Steps: Load each page and list every request
- Expected: No third-party request, at most 300KB in total and 25KB of script
- Test: test_resilience.py: test_no_third_party_requests_and_light_load

**TC-37. Console is clean**

- Preconditions and data: All three pages
- Steps: Load each page and read the console
- Expected: No message, except the browser's own note about the 404 status
- Test: test_resilience.py: test_console_is_clean

**TC-38. Layout shift**

- Preconditions and data: Chromium, both pages at 375x812
- Steps: Load the page and total the shifts. Repeat with fonts delayed by 0.6s
- Expected: At most 0.1
- Test: test_resilience.py: test_layout_does_not_shift. Slow fonts: manual

**TC-39. Mobile Lighthouse**

- Preconditions and data: Lighthouse installed
- Steps: Run the mobile audit on both pages
- Expected: Performance at least 90, accessibility and SEO at least 95
- Test: Manual

**TC-40. Print or save as PDF**

- Preconditions and data: Both pages, dark theme, scripts on
- Steps: Print, then return to the page
- Expected: All parts and details print, without the menu, list, Back or Next, in light colours. Afterwards the page is as it was
- Test: test_work_page.py: test_print_shows_everything_and_no_controls, and a PDF checked by eye

## Workflows and daily update

| Id | Title | Requirement | Priority | Last result |
|---|---|---|---|---|
| TC-41 | Workflow permissions and untrusted text | R21, R14 | High | Pass |
| TC-42 | Publishing waits for checks and the first go | R21 | High | Pass, in simulation and on GitHub |
| TC-43 | Daily update on a day without work | R20 | High | Pass |
| TC-44 | Daily update keeps notes and neutralises titles | R20, R14 | High | Pass |
| TC-45 | Daily update content | R20 | Medium | Pass |
| TC-46 | Documents match the site and link correctly | R20 | Medium | Not run for the new version |
| TC-47 | Workflows on GitHub | R21 | High | Partly tested. The check, publishing and live check passed in run 51692773724. The evening schedule ran on 25 and 26 December (runs 51758361557 and 51921970469), about 6.5 hours late. A pull request run has not been seen |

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


## Gaps from the mock review

Every gap in [the data review](../pm-decisions/2026-12-24-mock-review-data.json) and [the design review](../ux-designs/2026-12-24-mock-review-design.json) that still applies has at least one case. The gaps about the made-up login case no longer apply, because the case left the site.

| Gap | Title | Cases |
|---|---|---|
| GAP-D01 | Dan's result contradicts the case | No longer applies (D34) |
| GAP-D02 | Ben's result is missing and passwords are not shown | No longer applies (D34) |
| GAP-D03 | Cora's starting state is wrong | No longer applies (D34) |
| GAP-D04 | Design instruction left in as copy | No longer applies (D34) |
| GAP-D05 | State cards say things the case does not | No longer applies (D34) |
| GAP-D06 | Jargon labels | TC-62 |
| GAP-D07 | Answers are given away and not explained | No longer applies (D34) |
| GAP-D08 | Label, promise and AI draft wording | No longer applies (D34) |
| GAP-D09 | Missing stage, report and evidence | No longer applies (D34) |
| GAP-D10 | Two sections the mock does not show | TC-72 |
| GAP-U01 | Two looks on one site | TC-59, TC-72 |
| GAP-U02 | The header differs from the home page | TC-56, TC-71 |
| GAP-U03 | No dark theme or phone layout | TC-23, TC-27, TC-30, TC-65 |
| GAP-U04 | Answers and controls have no states | TC-19, TC-59 |
| GAP-U05 | Colours compete | TC-23, TC-59 |
| GAP-U06 | Text sizes jump between stages | TC-59, TC-67 |
| GAP-U07 | No style for code or error text | No longer applies (D34) |
| GAP-U08 | How the stages work is not defined | TC-11, TC-20, TC-34, TC-40, TC-64, TC-66, TC-70, TC-73 |
| GAP-U09 | The made-up label scrolls away | No longer applies (D34) |

## Removed cases

These covered parts that no longer exist, some of them only in a draft. Their numbers are not used again.

| Id | Title | Why |
|---|---|---|
| TC-03 | The sample label is present in all three places | The made-up case left the site (D34). TC-04 and TC-78 cover the label and the removal |
| TC-16 | Case values agree everywhere | The case left the site |
| TC-17 | The case is technically sound | The case left the site |
| TC-25 | Code blocks scroll by keyboard | No code block is left on the site |
| TC-54 | The two questions | The questions left the site |
| TC-57 | Answers have a visible border | The answers left the site |
| TC-58 | Tables stay real tables on a phone | No table is left on the site |
| TC-74 | Extra detail starts closed | TC-67 now covers it |
| TC-68 | Test data and results match the case | The case left the site |
| TC-12 | Check with nothing selected | There is no Check button. TC-54 covers the questions |
| TC-13 | Check every answer | Answers show at once. TC-54 replaces it |
| TC-14 | Show the answer, then Start over | There is no Show the answer or Start over button |
| TC-15 | The question does not give its answer away | TC-54 now covers it for both questions |
| TC-24 | Radio button contrast | The answers are buttons with a border. TC-57 covers the border |

## First version, results 2026-12-24

Kept as history. The titles are the ones used then.

| Id | Title | Result |
|---|---|---|
| TC-01 | Role facts match the brief | Pass |
| TC-02 | Wording is no stronger than the brief | Pass |
| TC-03 | The sample label is present in all three places | Pass |
| TC-04 | The sample label stays in view | Pass |
| TC-05 | All sections and entries are present | Pass |
| TC-06 | Outbound links are the approved ones | Pass |
| TC-07 | Links open the right place | Partly run: GitHub profile, four repositories, both documentation links and film answer 200; LinkedIn not verified, it blocks automated requests |
| TC-08 | No private details in the repository | Pass |
| TC-09 | Images hold no text metadata | Pass |
| TC-10 | Search and social metadata | Pass |
| TC-11 | Move through all nine stages | Pass |
| TC-12 | Check with nothing selected | Pass |
| TC-13 | Check every answer | Pass |
| TC-14 | Show the answer, then Start over | Pass |
| TC-15 | The question does not give its answer away | Pass |
| TC-16 | Case values agree everywhere | Pass |
| TC-17 | The case is technically sound | Pass |
| TC-18 | Headings, landmarks and section links | Pass |
| TC-19 | Focus is always visible | Fail: BUG-13 (Firefox only, partly covered) |
| TC-20 | Answer a decision by keyboard only | Pass |
| TC-21 | Skip link and small-screen menu | Pass |
| TC-22 | Target size | Pass |
| TC-23 | Text contrast in both themes | Pass. Lowest is 5.88:1 |
| TC-24 | Radio button contrast | Pass. Lowest is 4.64:1 |
| TC-25 | Code blocks scroll by keyboard | Pass |
| TC-26 | Screen reader pass | Not run |
| TC-27 | Every stage fits every width | Pass |
| TC-28 | 404 and no-script layouts fit | Pass |
| TC-29 | Real browser zoom at 200% | Not run |
| TC-30 | Theme follows the system, then the choice | Pass |
| TC-31 | Reduced motion | Pass |
| TC-32 | Real phone and Safari | Not run |
| TC-33 | Storage blocked | Pass |
| TC-34 | Scripts off | Pass |
| TC-35 | Missing address, nested | Pass |
| TC-36 | Requests and page weight | Pass. 136KB, 9.0KB of script |
| TC-37 | Console is clean | Pass |
| TC-38 | Layout shift | Pass. 0, and 0.003 with slow fonts |
| TC-39 | Mobile Lighthouse | Not run, not installed |
| TC-40 | Print or save as PDF | Pass |
| TC-41 | Workflow permissions and untrusted text | Pass |
| TC-42 | Publishing waits for checks and the first go | Pass, in simulation and on GitHub |
| TC-43 | Daily update on a day without work | Pass |
| TC-44 | Daily update keeps notes and neutralises titles | Pass |
| TC-45 | Daily update content | Pass |
| TC-46 | Documents match the site and link correctly | Pass |
| TC-47 | Workflows on GitHub | Partly run: [51663861301](https://github.com/sakshii-patiil/sakshii-patiil.github.io/actions/runs/51663861301) failed on tool setup; [51664090473](https://github.com/sakshii-patiil/sakshii-patiil.github.io/actions/runs/51664090473) passed with publishing held; [51664489938](https://github.com/sakshii-patiil/sakshii-patiil.github.io/actions/runs/51664489938) failed on purpose for one wrong number; [51664591626](https://github.com/sakshii-patiil/sakshii-patiil.github.io/actions/runs/51664591626) published. Daily update passed when started by hand; its schedule is not yet seen |
