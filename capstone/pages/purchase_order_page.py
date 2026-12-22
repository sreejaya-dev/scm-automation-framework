import re

from playwright.sync_api import Page, expect


class PurchaseOrderPage:
    PO_NUMBER = re.compile(r"45\d{8}")

    def __init__(self, page: Page):
        self.page = page
        self.create_button = page.get_by_role("button", name="Create")
        self.back_button = page.get_by_role("button", name="Back")
        self.vendor = page.get_by_label("Vendor")
        self.material = page.get_by_label("Material")
        self.quantity = page.get_by_label("Quantity")
        self.plant = page.get_by_label("Plant")
        self.save_button = page.get_by_role("button", name="Save")
        self.status = page.get_by_role("status")
        self.create_heading = page.get_by_role("heading", name="Create Purchase Order")
        self.quantity_error = page.get_by_text("Enter a quantity greater than 0")

    def open_create_form(self) -> None:
        self.create_button.click()

    def expect_save_disabled(self) -> None:
        expect(self.save_button).to_be_disabled()

    def expect_save_enabled(self) -> None:
        expect(self.save_button).to_be_enabled()

    def enter_vendor(self, vendor: str) -> None:
        self.vendor.fill(vendor)

    def enter_material(self, material: str) -> None:
        self.material.fill(material)

    def enter_quantity(self, qty: str) -> None:
        self.quantity.fill(str(qty))

    def expect_quantity(self, qty: str) -> None:
        expect(self.quantity).to_have_value(str(qty))

    def select_plant(self, plant: str) -> None:
        self.plant.select_option(plant)

    def click_save(self) -> None:
        self.save_button.click()

    def expect_quantity_error(self) -> None:
        expect(self.quantity_error).to_be_visible()

    def expect_create_form_open(self) -> None:
        expect(self.create_heading).to_be_visible()

    def expect_no_po_reported(self) -> None:
        expect(self.status).not_to_contain_text("Purchase Order")

    def save(self) -> str:
        """Click Save, wait for the confirmation, and return the new PO number."""
        self.click_save()
        expect(self.status).to_contain_text("Purchase Order 45")
        # Read only after the expect has waited for the PO number to appear
        return self.PO_NUMBER.search(self.status.inner_text()).group()

    def back_to_list(self) -> None:
        self.back_button.click()

    def expect_po_listed(self, po_number: str) -> None:
        expect(self.page.get_by_role("row").filter(has_text=po_number)).to_be_visible()
