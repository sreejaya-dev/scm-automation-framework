from playwright.sync_api import Page, expect

STOCK_OVERVIEW = "Stock Overview Unrestricted"
MANAGE_PURCHASE_ORDERS = "Manage Purchase Orders"
SALES_ORDER_FULFILMENT = "Sales Order Fulfilment"


class LaunchpadPage:
    def __init__(self, page: Page):
        self.page = page
        self.heading = page.get_by_role("heading", name="SCM Launchpad")
        self.back_button = page.get_by_role("button", name="Back")

    def expect_loaded(self) -> None:
        expect(self.heading).to_be_visible()

    def open(self, tile_name: str) -> None:
        """Open a launchpad tile by its name, e.g. STOCK_OVERVIEW."""
        self.page.get_by_role("link", name=tile_name).click()

    def back(self) -> None:
        """Back button on a tile page; returns to the launchpad."""
        self.back_button.click()
