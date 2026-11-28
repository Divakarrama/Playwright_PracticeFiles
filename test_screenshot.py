
import time
from datetime import datetime

from playwright.sync_api import sync_playwright, expect, Playwright

def test_hande_popups(playwright:Playwright):
    browser=playwright.chromium.launch(headless=False)
    context=browser.new_context()
    page=context.new_page()
    page.goto("https://www.udemy.com/course/istqb-agile-testing/?couponCode=25BBPMXINACTIVE")
    #time_stamp=time.time()
    time_stamp=datetime.now().strftime('%y%m%d%H%M%S')
    page.screenshot(path=f'screenshot/s1_{time_stamp}.png')
    page.screenshot(path=f'screenshot/s2_{time_stamp}.png',full_page=True)
    subscribe=page.get_by_text('Subscribe')
    subscribe.screenshot(path=f'screenshot/s3_{time_stamp}.png')
