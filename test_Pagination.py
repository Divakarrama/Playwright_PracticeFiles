from playwright.sync_api import Page, Expect, expect


def test_pagination(page:Page):
    page.goto("https://practice.expandtesting.com/dynamic-pagination-table")
    has_pages=True
    file=open(r"C:\Users\Admin\PycharmProjects\Playwright\pagi.txt",'w',encoding="utf-8")

    while has_pages:
        rows=page.locator("#example tbody tr").all()
        for row in rows:
            print(row)
            file.write('\n'+row.inner_text())
        page.wait_for_timeout(5000)

        next_btn=page.locator("#example_next")

        is_disabled=next_btn.get_attribute('class')

        if 'disabled' in is_disabled:
            has_pages=False
        else:
            next_btn.click()
    file.close()

def test_pagiDropdown(page:Page):
        page.goto("https://practice.expandtesting.com/dynamic-pagination-table")
        select=page.locator(".form-select")
        dd=select.select_option(value='10')
        page.wait_for_timeout(5000)
        rows=page.locator("#example tbody tr")
        rows.count()
        expect(rows).to_have_count(10)