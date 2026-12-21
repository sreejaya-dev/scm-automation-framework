from playwright.sync_api import Page, expect
import pytest

@pytest.mark.stock
@pytest.mark.parametrize("material", ["MAT-1001", "MAT-1002", "MAT-1003"])
def test_stock(signed_in, materials, material):
    expected = str({m.number: m for m in materials}[material].stock)
    signed_in.get_by_role("link", name="Stock Overview Unrestricted").click()
    frame = signed_in.frame_locator("#appFrame")
    frame.get_by_label("Material").fill(material)
    frame.get_by_role("button", name="Go").click()
    row = frame.get_by_role("row").filter(has_text=material)
    expect(row.get_by_role("cell").nth(3)).to_have_text(expected)
