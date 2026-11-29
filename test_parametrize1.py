
import pytest
from playwright.sync_api import Page

l=[('divakarramakrishna@gmail.com','Suitlab@123','valid'),('abc@gmail.com','sdsd','invalid')]

@pytest.mark.parametrize('email,pwd,validity',l)
def test_list(email,pwd,validity,page):
    page.goto("https://intellipaat.com/")
    page.wait_for_load_state()
    page.locator("#menu-course-new-top-menu span:nth-child(4)").click()
    page.wait_for_timeout(5000)
    if validity=='valid':
        page.locator("//input[@name='log']").fill(email)
        page.locator("//input[@name='pwd']").fill(pwd)
        page.locator("//input[@id='lwa_wp-submit']").click()