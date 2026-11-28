from playwright.sync_api import Page, expect


def test_PD_accept(page:Page):
    page.goto("https://demo.automationtesting.in/Alerts.html")
    page.wait_for_timeout(5000)
    page.get_by_text("Alert with OK & Cancel ").click()
    page.wait_for_timeout(5000)
    page.on("dialog",lambda dialog:dialog.accept())
    page.locator("#CancelTab button").click()
    page.wait_for_timeout(5000)
    expect(page.locator("#demo")).to_have_text("You pressed Ok")



def test_PD_dismiss(page:Page):
    page.goto("https://demo.automationtesting.in/Alerts.html")
    page.wait_for_timeout(5000)
    page.get_by_text("Alert with OK & Cancel ").click()
    page.wait_for_timeout(5000)
    page.on("dialog", lambda dialog: dialog.dismiss())
    page.locator("#CancelTab button").click()
    expect(page.locator("#demo")).to_have_text("You Pressed Cancel")
    page.wait_for_timeout(5000)
