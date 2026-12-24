"""The case file: nine stages, two decisions, and one consistent story."""
import pytest

from conftest import go_to_stage

STAGES = [
    "1. User story and Jira ticket", "2. What the story does not say", "3. Test plan",
    "4. Test data", "5. Exploratory testing", "6. REST Assured API checks",
    "7. Database validation", "8. Reporting", "9. Automation",
]


def focused_text(page):
    return page.evaluate("document.activeElement.textContent")


def test_next_and_back_visit_every_stage_and_move_focus(open_page):
    page = open_page()
    heading = page.locator(".stage:visible h3")
    assert heading.inner_text() == STAGES[0]
    for title in STAGES[1:]:
        page.locator(".stage:visible .next").click()
        assert (heading.inner_text(), focused_text(page)) == (title, title)
        assert page.locator("#stage-list [aria-current=step]").count() == 1
    assert page.locator(".stage:visible .next").count() == 0
    for title in reversed(STAGES[:-1]):
        page.locator(".stage:visible").get_by_role("button", name="Back").click()
        assert focused_text(page) == title


@pytest.mark.parametrize("stage, best", [(2, "Where is the lock enforced"), (8, "Hold until the API")])
def test_decision(open_page, stage, best):
    page = open_page()
    go_to_stage(page, stage)
    decision = page.locator(".decision:visible")
    status = decision.get_by_role("status")
    check = decision.get_by_role("button", name="Check my answer")
    results = decision.locator(".option-result:visible")

    check.click()
    status.get_by_text("Choose an answer first.").wait_for()
    assert results.count() == 0

    for radio in decision.get_by_role("radio").all():
        radio.check()
        assert results.count() == 0, "an old result stays after a new choice"
        check.click()
        assert results.count() == 1
        status.get_by_text(results.text_content()).wait_for(state="attached")

    decision.get_by_role("button", name="Show the answer").click()
    assert results.count() == 3
    assert best in decision.locator("[data-best]").inner_text()

    page.get_by_role("button", name="Start over").click()
    assert focused_text(page) == STAGES[0]
    assert page.locator(".decision input:checked").count() == 0
    assert page.locator(".option-result:not([hidden])").count() == 0


def test_stage_2_does_not_give_the_answer_away(open_page):
    page = open_page()
    go_to_stage(page, 2)
    outcome = page.locator(".outcome")
    assert not outcome.is_visible(), "criterion 5 names the answer before the visitor chooses"
    page.locator(".decision:visible").get_by_role("button", name="Show the answer").click()
    assert outcome.is_visible()


@pytest.mark.parametrize("width, height", [(1440, 900), (375, 812)])
def test_sample_label_is_in_view_at_every_stage(open_page, width, height):
    page = open_page(width=width, height=height)
    page.locator(".hero").get_by_role("link", name="Open the case file").click()
    missing = []
    for number in range(1, 10):
        in_view = page.evaluate("""() => [...document.querySelectorAll('.case *')].some(e => {
            const box = e.getBoundingClientRect();
            return !e.children.length && /sample case/i.test(e.textContent)
                && box.height && box.top >= 64 && box.bottom <= innerHeight;
        })""")
        if not in_view:
            missing.append(number)
        if number < 9:
            page.locator(".stage:visible .next").click()
    assert not missing, f"no label in view after opening stages {missing}"


def test_sample_label_is_on_the_first_phone_screen(open_page):
    page = open_page(width=375, height=812)
    tag = page.locator(".hero .evidence-header").get_by_text("Sample case").bounding_box()
    assert tag["y"] + tag["height"] <= 812


def test_print_shows_the_whole_case_without_controls(open_page):
    page = open_page()
    page.emulate_media(media="print")
    assert page.locator(".stage:visible").count() == 9
    assert page.locator(".option-result:visible").count() == 6
    assert page.locator(".outcome").is_visible()
    assert page.locator("button:visible, .case input:visible").count() == 0


def test_case_values_agree_everywhere(open_page):
    page = open_page(java_script_enabled=False)
    text = {name: page.locator(selector).inner_text() for name, selector in {
        "preview": ".hero .evidence", "sql": "[data-name='Database validation']", "report": ".report",
    }.items()}
    for place, content in text.items():
        for value in ["14:02:10", "14:05:32", "9001"]:
            assert value in content, f"{value} is missing from the {place}"
    assert "DEMO-117" in text["preview"] and "DEMO-117" in text["report"]
    assert ".statusCode(403)" in page.locator("[data-name='API checks'] pre").inner_text()
