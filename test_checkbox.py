from playwright.sync_api import Page,expect


# def test_checkbox(page:Page):
#     page.goto("https://practice-automation.com/form-fields/")
#     Water=page.get_by_test_id('drink1')
#     Water.check()
#     page.wait_for_timeout(5000)
#     expect(Water).to_be_checked()
#     Water.uncheck()
#     page.wait_for_timeout(5000)
#     expect(Water).not_to_be_checked()



def test_checkbox1(page:Page):
    drinks=['Water','Milk','Coffee','Wine','Ctrl-Alt-Delight']
    page.goto("https://practice-automation.com/form-fields/")
    cbs=[]
    for drink in drinks:
        page.get_by_label(drink)
        cbs.append(page.get_by_label(drink))
    for c in cbs:
        c.check()
        expect(c).to_be_checked()
    for c in cbs[-3:]:
        c.uncheck()

    for c in cbs:
        if c.is_checked():
          expect(c).to_be_checked()
        else:
            c.check()
            expect(c).to_be_checked()

    r=[1,3,2]
    for rand in r:
        cbs[rand].uncheck()

    for label in drinks :
        if label=='ctrl-alt-delight':
            cb1=page.get_by_label(label)
            cb1.uncheck()





    # cbs=[page.get_by_label(drink) for drink in drinks]
    # print(cbs)
    # print(len(cbs))