from playwright.sync_api import Page, expect


def test_KBA(page:Page):
    page.goto("http://roboform.com/filling-test-all-fields")
    inpt=page.locator("div input[name='01___title']")
    inpt.focus()
    page.keyboard.insert_text("Family")
    page.keyboard.press('Tab')
    page.keyboard.insert_text("Vanmayi")
    page.keyboard.press('Control+A')
    page.keyboard.press('Control+C')
    page.keyboard.press('Tab')
    page.keyboard.press('Control+V')
    ftsname=page.locator("input[name='02frstname']")

    expect(ftsname).to_have_value("Vanmayi")

    page.wait_for_timeout(5000)
