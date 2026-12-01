import csv
from playwright.sync_api import Page
import pytest
l=[]

file=open('Parameter.csv',newline='',encoding='utf-8')
data=csv.DictReader(file)

for d in data:
    l.append((d['email'],d['password'],d['validity']))

print(l)

@pytest.mark.parametrize(('email','password','validity'),l)
def test_csv(email,password,validity,page:Page):
    page.goto('https://intellipaat.com/')
    page.wait_for_load_state()
    page.locator("#menu-course-new-top-menu span:nth-child(4)").click()
    page.wait_for_timeout(5000)
    page.locator("//input[@name='log']").fill(email)
    page.locator("//input[@name='pwd']").fill(password)
    page.locator("//input[@id='lwa_wp-submit']").click()

    if validity == 'valid':
        print("valid credentials")
    else:
        print("invalid credentials")



