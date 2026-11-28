from urllib.parse import urlsplit

from playwright.sync_api import expect, sync_playwright


def test_search_for_t_shirts():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            page.goto(
                "http://www.automationpractice.pl/index.php",
                wait_until="domcontentloaded",
            )
            assert urlsplit(page.url).hostname in {
                "automationpractice.pl",
                "www.automationpractice.pl",
            }, f"Unexpected redirect while opening the shop: {page.url}"

            search_box = page.locator("#search_query_top")
            expect(search_box).to_be_visible()
            search_box.fill("T-shirts")
            page.locator("#submit_search").click()

            product = page.get_by_text("Faded Short Sleeve T-shirts", exact=True)
            expect(product).to_be_visible(timeout=15000)
        finally:
            browser.close()
