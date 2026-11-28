from playwright.sync_api import Page, expect


def test_wt(page:Page):
    page.goto("https://practice.expandtesting.com/tables")
    table=page.locator("#table1")
    theads=table.locator(" thead tr th")
    print(theads.count())
    trows = table.locator("tbody tr")
    trows_text=table.locator("tbody tr").all_inner_texts()
    print(type(trows))
    count=len(trows_text)
    for i in range(count):
        if trows.nth(i).locator('td').nth(1)=="Jason":
            break



    # trows.locator('td')
    # first_row=trows.nth(0)
    # first_row_texts=first_row.locator('td').all_text_contents()
    # for text in first_row_texts:
    #     print(text.strip())
    # expect(first_row).to_be_visible()
    # smith=first_row.locator("td").nth(0).text_content()
    # print(smith)
