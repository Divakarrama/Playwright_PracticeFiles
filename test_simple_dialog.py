from playwright.sync_api import Page


def test_SDB(page:Page):
    page.goto("https://demo.automationtesting.in/Alerts.html")
    def handle_dialog(dialog):
        dialog.accept()
    page.on("dialog",handle_dialog)
    page.locator("#OKTab button").click()
    page.wait_for_timeout(5000)



def test_SDB1(page:Page):
    page.goto("https://demo.automationtesting.in/Alerts.html")
    page.on("dialog",lambda dialog:dialog.accept())
    page.locator("#OKTab button").click()
    page.wait_for_timeout(5000)
