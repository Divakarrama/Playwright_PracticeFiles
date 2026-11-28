import os

from playwright.sync_api import Page


# def test_dAprroach1(page:Page):
#     page.goto("https://rahulshettyacademy.com/upload-download-test/")
#     def handle_download(download):
#         download.save_as("d.xlsx")
#     page.on("download", handle_download)
#     page.locator("#downloadButton").click()
#     page.wait_for_timeout(5000)  # Wait for the download to complete
#
def test_dAprroach2(page:Page):
    page.goto("https://rahulshettyacademy.com/upload-download-test/")
    page.on("download",lambda download:download.save_as("d1.xlsx"))
    page.locator("#downloadButton").click()
    page.wait_for_timeout(5000)  # Wait for the download to complete
    if os.path.exists("d1.xlsx"):
        print("File downloaded successfully into current directory")