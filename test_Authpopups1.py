from playwright.sync_api import Playwright


def test_handlepopup(playwright:Playwright):
    browser=playwright.chromium.launch(headless=False)
    context=browser.new_context(http_credentials={'username':'admin','password':'vinothqa'})
    # context=browser.new_context()
    page=context.new_page()
    page.goto('https://vinothqaacademy.com/basic-auth-demo/')
    page.locator('.demo-link').click()
    page.wait_for_timeout(5000)
    page.wait_for_load_state()