import re
import time

from playwright.sync_api import Page, expect

# def test_verify_builtin_locators(page: Page):
#     page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
#     #time.sleep(5)
#     page.wait_for_timeout(5000)
#     NC=page.get_by_alt_text("logo image")
#     expect(NC).to_be_visible()


def test_page_getByText(page: Page):
    page.goto("https://referral-community.kadegree.in/")
    page.wait_for_timeout(5000)
    page.get_by_title("title-link")
    page.wait_for_timeout(5000)
