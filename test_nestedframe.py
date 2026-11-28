import pytest
from playwright.sync_api import sync_playwright, expect,Page


def test_frames(page: Page):
    page.goto("https://ui.vision/demo/webtest/frames/")
    page.wait_for_timeout(5000)
    frame = page.frame(url="https://ui.vision/demo/webtest/frames/frame_3")
    cfs = frame.child_frames
    cf=cfs[0]
    cf.get_by_role('radio',name='Hi, I am the UI.Vision IDE').click()
    # cf=cfs[0]
    # cf.get_by_role('radio',name='Hi, I am the UI.Vision IDE').click()


