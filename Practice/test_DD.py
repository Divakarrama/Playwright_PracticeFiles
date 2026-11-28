from playwright.sync_api import Page, expect


# def test_title(page:Page):
#     page.goto("https://bstackdemo.com/")
#     page.locator('select[xpath="1"]').select_option(label='Lowest to highest')
#     page.wait_for_timeout(5000)
#     page.locator('select[xpath="1"]').select_option(value='lowestprice')



def test_DD(page:Page):
    page.goto("https://practice.expandtesting.com/dropdown")
    # page.locator("#dropdown").select_option(label=["Option 1","Option 2"])
    # page.locator("#dropdown").select_option(value=["1", "2"])
    # page.locator("#dropdown").select_option(index=[1,2])
    expect(page.locator("#dropdown")).to_have_count(3)


