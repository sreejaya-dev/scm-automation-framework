import csv
from pathlib import Path

import pytest

from pages import MANAGE_PURCHASE_ORDERS, STOCK_OVERVIEW, LaunchpadPage, PurchaseOrderPage

PO_CSV = Path(__file__).resolve().parents[1] / "data" / "purchase_orders.csv"


def _load_po_rows():
    """Read purchase_orders.csv once, at collection time, and return its rows as dicts."""
    with open(PO_CSV, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


PO_ROWS = _load_po_rows()


@pytest.mark.p2p
@pytest.mark.parametrize("row", PO_ROWS, ids=[r["po"] for r in PO_ROWS])
def test_created_purchase_order_is_saved_and_listed(signed_in, row):
    launchpad = LaunchpadPage(signed_in)
    po_page = PurchaseOrderPage(signed_in)

    launchpad.open(STOCK_OVERVIEW)
    launchpad.back()
    launchpad.open(MANAGE_PURCHASE_ORDERS)
    po_page.open_create_form()

    po_page.expect_save_disabled()
    po_page.enter_vendor(row["vendor"])
    po_page.expect_save_disabled()
    po_page.enter_material(row["material"])
    po_page.expect_save_disabled()
    po_page.enter_quantity(row["qty"])

    po_page.expect_quantity(row["qty"])
    po_page.expect_save_enabled()
    po_page.select_plant(row["plant"])

    po_number = po_page.save()
    po_page.back_to_list()
    po_page.expect_po_listed(po_number)


def test_zero_quantity_blocks_purchase_order_creation(signed_in):
    LaunchpadPage(signed_in).open(MANAGE_PURCHASE_ORDERS)
    po_page = PurchaseOrderPage(signed_in)
    po_page.open_create_form()

    po_page.enter_vendor("V-200")
    po_page.enter_material("MAT-1001")
    po_page.enter_quantity("0")
    po_page.click_save()

    po_page.expect_quantity_error()

    po_page.expect_create_form_open()
    po_page.expect_no_po_reported()

