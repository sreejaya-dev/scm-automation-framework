import pytest

from pages import SALES_ORDER_FULFILMENT, LaunchpadPage, SalesOrderPage
from utils.data_loader import load_flow

SO_DATA = load_flow("sales_orders")


@pytest.mark.o2c
def test_sales_order_is_confirmed_and_delivered(signed_in):
    case = SO_DATA["order"]
    LaunchpadPage(signed_in).open(SALES_ORDER_FULFILMENT)
    so_page = SalesOrderPage(signed_in)

    so_page.open_create_form()
    so_page.enter_customer(case["customer"])
    so_page.enter_material(case["material"])
    so_page.enter_quantity(case["qty"])
    so_number = so_page.save()

    so_page.open_order(so_number)
    so_page.check_availability()
    so_page.expect_confirmed_quantity(case["qty"])
    so_page.expect_order_status("Confirmed")

    so_page.create_delivery()
    so_page.expect_order_status("Delivered")


@pytest.mark.o2c
def test_delivery_is_blocked_when_material_is_not_available(signed_in):
    case = SO_DATA["unavailable"]
    LaunchpadPage(signed_in).open(SALES_ORDER_FULFILMENT)
    so_page = SalesOrderPage(signed_in)

    so_page.open_create_form()
    so_page.enter_customer(case["customer"])
    so_page.enter_material(case["material"])
    so_page.enter_quantity(case["qty"])
    so_number = so_page.save()

    so_page.open_order(so_number)
    so_page.check_availability()
    so_page.expect_confirmed_quantity("0")
    so_page.expect_order_status("Not confirmed")

    so_page.delivery_button.click()
    so_page.expect_error("Run the availability check first")
    so_page.expect_order_status("Not confirmed")
