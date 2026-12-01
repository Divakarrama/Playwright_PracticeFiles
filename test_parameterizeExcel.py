import openpyxl
import pytest
from playwright.sync_api import Page

l=[]
wb=openpyxl.load_workbook('test.xlsx')
sheet=wb.active

for row in sheet.iter_rows(min_row=2, values_only=True):
    l.append(row)

@pytest.mark.parametrize(('email','password','validity'),l)
def test_excel(email,password,validity,page:Page):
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