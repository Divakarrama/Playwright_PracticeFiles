from playwright.sync_api import Page,expect

#
# def test_CSS(page: Page):
#     page.goto("https://testpages.eviltester.com/pages/basics/basic-web-page/")
#     page.wait_for_timeout(5000)
#     page.locator("button#button1").click()
#     page.wait_for_timeout(5000)
#     page.locator("a.nav-link").click()
#     page.wait_for_timeout(5000)
#
# def test_CSS2(page: Page):
#     page.goto("https://demowebshop.tricentis.com/")
#     page.locator('input.button-1.search-box-button').click()
#     page.locator('.button-1.search-box-button').click()
#     page.wait_for_timeout(5000)
#
# def test_Xpath(page:Page):
#         page.goto("https://demowebshop.tricentis.com/")
#         products = page.locator("//ul/li/a[contains(@href, '/books')]")
#         expect(products).to_have_count(3)
#         print(products.all_text_contents())
#         print(products.first.text_content())

