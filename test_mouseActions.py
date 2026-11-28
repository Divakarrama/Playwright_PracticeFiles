from playwright.sync_api import Page, expect


# def test_mh(page:Page):
#     page.goto("https://practice.expandtesting.com/tables")
#     API=page.get_by_text("API Testing",exact=True)
#     API.hover()
#     page.wait_for_timeout(5000)
#
# def test_rc(page:Page):
#     page.goto("http://swisnl.github.io/jQuery-contextMenu/demo.html")
#     rt=page.locator("p span")
#     rt.click(button='right')
#     page.wait_for_timeout(5000)
#     page.on('dialog',lambda dialog:dialog.accept())
#
#     cut=page.locator(".context-menu-list li:nth-child(2)")
#     cut.click()

# def test_doubleclick(page:Page):
#     page.goto("https://redragonshop.com/pages/mouse-tester")
#     clk=page.locator("#stTotal")
#     clk.dblclick()
#     txt=clk.inner_text()
#     print(txt)

# def test_dragAndDrop1(page:Page):
#     page.goto("https://h5p.org/drag-and-drop#example=711")
#     frame=page.frame_locator("#h5p-iframe-712")
#     page.wait_for_timeout(5000)
#     s=frame.get_by_role('button',name='Vaccinium')
#     t=frame.locator('div div .ui-droppable')
#     s.hover()
#     page.mouse.down()
#     t.hover()
#     page.mouse.up()


# def test_dragAndDrop2(page:Page):
#     page.goto("https://h5p.org/drag-and-drop#example=711")
#     frame=page.frame_locator("#h5p-iframe-712")
#     page.wait_for_timeout(5000)
#     s=frame.get_by_role('button',name='Vaccinium')
#     t=frame.locator('div div .ui-droppable')
#     s.drag_to(t)


