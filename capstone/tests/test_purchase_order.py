from playwright.sync_api import Page, expect
import pytest, re

def test_po(signed_in):
    signed_in.get_by_role("link", name="Stock Overview Unrestricted").click()
    signed_in.get_by_role("button", name="Back").click()
    signed_in.get_by_role("link", name="Manage Purchase Orders").click()
    signed_in.get_by_role("button", name="Create").click()
    save = signed_in.get_by_role("button", name="Save")

    # Save stays disabled until the mandatory fields (Vendor, Material, Quantity) are filled
    expect(save).to_be_disabled()
    signed_in.get_by_label("Vendor").fill("V-200")
    expect(save).to_be_disabled()
    signed_in.get_by_label("Material").fill("MAT-1001")
    expect(save).to_be_disabled()
    signed_in.get_by_label("Quantity").fill("25")

    # The status message only appears after Save, so there is nothing to check yet
    expect(signed_in.get_by_label("Quantity")).to_have_value("25")
    expect(save).to_be_enabled()
    signed_in.get_by_label("Plant").select_option("1000")

    signed_in.get_by_role("button", name="Save").click()
    # no sleep: the assertion waits for the busy indicator to finish
    expect(signed_in.get_by_role("status")).to_contain_text("Purchase Order 45")
    # Read only after the expect above has waited for the PO number to appear
    message = signed_in.get_by_role("status").inner_text()
    po = re.search(r"45\d{8}", message).group()
    signed_in.get_by_role("button", name="Back").click()
    expect(signed_in.get_by_role("row").filter(has_text=po)).to_be_visible()


def test_po_zero_quantity_rejected(signed_in):
    signed_in.get_by_role("link", name="Manage Purchase Orders").click()
    signed_in.get_by_role("button", name="Create").click()

    signed_in.get_by_label("Vendor").fill("V-200")
    signed_in.get_by_label("Material").fill("MAT-1001")
    signed_in.get_by_label("Quantity").fill("0")

    signed_in.get_by_role("button", name="Save").click()

    # Field error appears under the Quantity field once Save is clicked
    expect(signed_in.get_by_text("Enter a quantity greater than 0")).to_be_visible()

    # No PO is created: the form stays open and no PO number is reported
    expect(signed_in.get_by_role("heading", name="Create Purchase Order")).to_be_visible()
    expect(signed_in.get_by_role("status")).not_to_contain_text("Purchase Order")

