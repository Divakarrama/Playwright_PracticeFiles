from playwright.sync_api import Playwright


def test_trace(playwright:Playwright):
    browser=playwright.chromium.launch(headless=False)
    context=browser.new_context()
    context.tracing.start(screenshots=True,snapshots=True)
    page=context.new_page()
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
    context.tracing.stop(path=r'tracing\tracing.zip')
