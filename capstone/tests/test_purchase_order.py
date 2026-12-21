import csv
from pathlib import Path

from playwright.sync_api import Page, expect
import pytest, re

PO_CSV = Path(__file__).resolve().parents[1] / "data" / "purchase_orders.csv"


def _load_po_rows():
    """Read purchase_orders.csv once, at collection time, and return its rows as dicts."""
    with open(PO_CSV, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


PO_ROWS = _load_po_rows()


@pytest.mark.p2p
@pytest.mark.parametrize("row", PO_ROWS, ids=[r["po"] for r in PO_ROWS])
def test_po(signed_in, row):
    signed_in.get_by_role("link", name="Stock Overview Unrestricted").click()
    signed_in.get_by_role("button", name="Back").click()
    signed_in.get_by_role("link", name="Manage Purchase Orders").click()
    signed_in.get_by_role("button", name="Create").click()
    save = signed_in.get_by_role("button", name="Save")

    # Save stays disabled until the mandatory fields (Vendor, Material, Quantity) are filled
    expect(save).to_be_disabled()
    signed_in.get_by_label("Vendor").fill(row["vendor"])
    expect(save).to_be_disabled()
    signed_in.get_by_label("Material").fill(row["material"])
    expect(save).to_be_disabled()
    signed_in.get_by_label("Quantity").fill(row["qty"])

    # The status message only appears after Save, so there is nothing to check yet
    expect(signed_in.get_by_label("Quantity")).to_have_value(row["qty"])
    expect(save).to_be_enabled()
    signed_in.get_by_label("Plant").select_option(row["plant"])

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

