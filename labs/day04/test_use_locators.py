from playwright.sync_api import Page, expect
import pytest

@pytest.mark.parametrize("material,stock", [("MAT-1001", "120"), ("MAT-1002", "0"), ("MAT-1003", "45")])
def test_stock(signed_in, material, stock):
    signed_in.get_by_role("link", name="Stock Overview Unrestricted").click()
    frame = signed_in.frame_locator("#appFrame")
    frame.get_by_label("Material").fill(material)
    frame.get_by_role("button", name="Go").click()
    row = frame.get_by_role("row").filter(has_text=material)
    expect(row.get_by_role("cell").nth(3)).to_have_text(stock)
