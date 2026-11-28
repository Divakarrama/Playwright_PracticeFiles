from playwright.sync_api import Page


from playwright.sync_api import Page

def test_KBA(page: Page):
    page.goto("https://codepen.io/TLadd/pen/PoGoQeV")
    frame = page.frame_locator("iframe#result")
    page.wait_for_timeout(5000)
    frame.get_by_role("button", name="Click Shadow").click()