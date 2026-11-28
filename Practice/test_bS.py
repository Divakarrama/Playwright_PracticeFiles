from playwright.sync_api import Page


def test_bootstrapdropdown(page : Page):
    # Launch the URL
    page.goto("https://getbootstrap.com/docs/4.0/components/dropdowns/")
    page.locator("a[class='btn btn-secondary dropdown-toggle']").click()
    DDwns=page.locator("div[class='dropdown-menu show']")
    DDwns.all()
