from playwright.sync_api import sync_playwright, expect, Page

def test_verify_chrome_cpu_load(page:Page):
    page.goto("https://practice.expandtesting.com/dynamic-table")

    # locating the table
    table=page.locator("#taskTable tbody")
    rows=table.locator("tr").all()
    CPU=''
    for row in rows:
        chrome=row.locator("td").nth(0).inner_text()
        if chrome=="Chrome":
            CPU=row.locator("td:has-text('%')").inner_text()
            print("Chrome CPU is",CPU)
            break
    expect(page.locator("#chrome-cpu")).to_contain_text(CPU)