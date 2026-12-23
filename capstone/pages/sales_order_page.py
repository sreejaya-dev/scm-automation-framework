import re

from playwright.sync_api import Page, expect

SO_CREATED = re.compile(r"Sales Order (\d+) created")
DELIVERY_CREATED = re.compile(r"Outbound delivery (\d+) created")


class SalesOrderPage:
    """Sales Order Fulfilment: create an order, check availability, create the delivery."""

    def __init__(self, page: Page):
        self.page = page
        self.create_button = page.get_by_role("button", name="Create", exact=True)
        self.customer = page.get_by_label("Customer")
        self.material = page.get_by_label("Material")
        self.quantity = page.get_by_label("Quantity")
        self.save_button = page.get_by_role("button", name="Save")
        self.status = page.get_by_role("status")
        self.check_button = page.get_by_role("button", name="Check availability")
        self.delivery_button = page.get_by_role("button", name="Create delivery")
        self.confirmed_quantity = page.get_by_label("Confirmed quantity")
        self.order_status = page.get_by_label("Status")

    def open_create_form(self) -> None:
        self.create_button.click()

    def enter_customer(self, customer: str) -> None:
        self.customer.fill(customer)

    def enter_material(self, material: str) -> None:
        self.material.fill(material)

    def enter_quantity(self, qty: str) -> None:
        self.quantity.fill(str(qty))

    def save(self) -> str:
        """Save the order, wait for the confirmation, and return the new sales order number."""
        self.save_button.click()
        expect(self.status).to_contain_text("Sales Order ")
        return SO_CREATED.search(self.status.inner_text()).group(1)

    def open_order(self, so_number: str) -> None:
        self.page.get_by_role("link", name=so_number, exact=True).click()

    def check_availability(self) -> None:
        self.check_button.click()

    def create_delivery(self) -> str:
        """Create the outbound delivery and return its number."""
        self.delivery_button.click()
        expect(self.status).to_contain_text("Outbound delivery")
        return DELIVERY_CREATED.search(self.status.inner_text()).group(1)

    def expect_confirmed_quantity(self, qty: str) -> None:
        expect(self.confirmed_quantity).to_have_value(str(qty))

    def expect_order_status(self, text: str) -> None:
        expect(self.order_status).to_have_value(text)

    def expect_error(self, message: str) -> None:
        expect(self.page.get_by_text(message, exact=True)).to_be_visible()
