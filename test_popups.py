from playwright.sync_api import Playwright, expect

def test_popups(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://testpages.kzar.co.uk/popups/#")
    page.on("popup", lambda popup: popup.wait_for_load_state())
    popup=page.get_by_role("link",name='Open popup')
    popup.click()
    page.wait_for_timeout(5000)