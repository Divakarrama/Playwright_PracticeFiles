from playwright.sync_api import Page



def test_title(page:Page):
    page.goto("https://bstackdemo.com/")
    titles=page.locator("//p[@class='shelf-item__title']")

