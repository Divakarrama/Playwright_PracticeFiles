import json
import pytest
from playwright.sync_api import Page

l=[]

with open('paraJSON.json','r') as Jdata:
    data=json.load(Jdata)

for d in data:
    l.append((d["email"],d["password"],d["validity"]))

@pytest.mark.parametrize('email,pwd,validity',l)
def test_list(email,pwd,validity,page):
    page.goto("https://intellipaat.com/")
    page.wait_for_load_state()
    page.locator("#menu-course-new-top-menu span:nth-child(4)").click()
    page.wait_for_timeout(5000)
    page.locator("//input[@name='log']").fill(email)
    page.locator("//input[@name='pwd']").fill(pwd)
    page.locator("//input[@id='lwa_wp-submit']").click()

    if validity=='valid':
        print("valid credentials")
    else:
        print("invalid credentials")
