import pytest
from playwright.sync_api import sync_playwright, expect,Page


def test_frames(page: Page):
    page.goto("https://ui.vision/demo/webtest/frames/")
    frame1=page.frame(url="https://ui.vision/demo/webtest/frames/frame_4")
    input_box=frame1.locator("input[type='text']")
    input_box.fill("Divakar")
    expect(input_box).to_have_value("Divakar")