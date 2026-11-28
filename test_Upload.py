from playwright.sync_api import Page, expect

#
# def test_KBA(page:Page):
#     page.goto("https://davidwalsh.name/demo/multiple-file-upload.php")
#     page.locator("input[name='filesToUpload']").set_input_files("C:\\Users\\Admin\\OneDrive\\Desktop\\NOC.jpeg")
#     page.wait_for_timeout(5000)
#     expect(page.get_by_text("NOC.jpeg")).to_be_visible()


def test_KBA(page:Page):
    page.goto("https://davidwalsh.name/demo/multiple-file-upload.php")
    files=["C:\\Users\\Admin\\OneDrive\\Desktop\\Form35.jpeg", "C:\\Users\\Admin\\OneDrive\\Desktop\\INTERVIEW QUESTIONS ASKED.docx"]
    page.locator("input[name='filesToUpload']").set_input_files(files)
    page.wait_for_timeout(5000)
    file=page.locator("#fileList li:nth-child(1)")
    expect(file).to_have_text("Form35.jpeg")
    page.locator("input[name='filesToUpload']").set_input_files([])
    page.wait_for_timeout(5000)
    expect(page.locator("#fileList")).to_have_text("No Files Selected")


