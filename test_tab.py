from playwright.async_api import Playwright
from playwright.sync_api import Page


def test_tab(playwright:Playwright):
    browser=playwright.chromium.launch(headless=False)
    context=browser.new_context()
    page=context.new_page()
    page.goto("https://app.thetestingacademy.com/playwright/widgets/windows-tabs")
    page.on('page',lambda page:page.wait_for_load_state())
    page.locator('#anchor-blank').click()
    context.close()
    browser.close()
