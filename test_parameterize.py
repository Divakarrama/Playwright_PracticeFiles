
import pytest
from playwright.sync_api import Page

l=['Blue Top','Stylish Dress']
@pytest.mark.parametrize('item',l)
def test_list(item,page):
    page.goto("https://www.automationexercise.com")
    page.wait_for_load_state()
    page.locator("//a[@href='/products']").click()
    page.wait_for_timeout(5000)
    page.locator("#search_product").fill(item)
    page.locator("#submit_search").click()
    page.wait_for_timeout(5000)