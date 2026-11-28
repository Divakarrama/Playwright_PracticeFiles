from playwright.sync_api import Playwright, expect


# def test_run(playwright: Playwright):
#     browser = playwright.chromium.launch(headless=False)
#     new_context = browser.new_context()
#     page= new_context.new_page()
#     page.goto("https://thetestingacademy.com/")
#     expect(page).to_have_title("TheTestingAcademy | Learn Software Testing and Automation Testing")
#     page.wait_for_timeout(5000)
#     page1 = new_context.new_page()
#     page1.goto("https://www.automationexercise.com/")
#     expect(page1).to_have_title("Automation Exercise")


from playwright.sync_api import sync_playwright, expect, Playwright

def test_hande_popups(playwright:Playwright):
    browser=playwright.chromium.launch(headless=False)
    context=browser.new_context()
    page=context.new_page()

    page.goto("https://testpages.kzar.co.uk/popups/#")

    # def handle_popup(popup):
    #     popup.wait_for_load_state()
    #
    # page.on("popup",handle_popup)

    page.on("popup",lambda popup:popup.wait_for_load_state())
    page.locator("tbody tr:nth-child(2) td:nth-child(1) a").click()
    page.wait_for_timeout(5000)
    page.locator("tbody tr:nth-child(5) td:nth-child(1) a").click()
    all_popups=context.pages
    print("Total number of popups/pages:",len(all_popups))
    # capture urls of all teh popup pages
    for pw in all_popups:
        print("Popup/Page URL======>", pw.url)
        title=pw.title()
        print("Title======>", title)
        if "popup.html" in title:
            pw.get_by_role('button',name='Private Search').click()
            pw.wait_for_timeout(5000)
            pw.close() # close the playwright popup/window

    page.wait_for_timeout(5000)
    context.close()
    browser.close()


