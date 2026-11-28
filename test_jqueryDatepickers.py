from playwright.sync_api import Page

def select_date(page:Page,target_date,target_month,target_year,is_future):
    while True:
        current_month = page.locator("select[title='Change the month'] option:checked").inner_text()
        current_year = page.locator("select[title='Change the year'] option:checked").inner_text()
        if current_month == target_month and current_year == target_year:
            break
        if is_future==True:
            page.locator(".datepick-cmd-next ").click()
        else:
            page.locator(".datepick-cmd-prev  ").click()

    dates=page.locator('table tbody tr td').all()
    for date in dates:
            date_text=date.inner_text()
            if date_text==target_date:
                date.click()
                break


def test_date_picker(page:Page):
    page.goto("https://demo.automationtesting.in/Datepicker.html")
    date_input=page.locator("#datepicker2")
    date_input.click()
    target_date="18"
    target_month="July"
    target_year="2021"
    is_future=False
    select_date(page,target_date,target_month,target_year,is_future)
    #date_input.fill("06/02/2027")
    page.wait_for_timeout(5000)