from playwright.sync_api import Page, expect

UNRESTRICTED_COLUMN = 3  # Material, Description, Plant, Unrestricted, Reserved, ATP


class StockOverviewPage:
    """Stock Overview tile. The app renders inside the #appFrame iframe, so every locator goes through it."""

    def __init__(self, page: Page):
        self.frame = page.frame_locator("#appFrame")
        self.material_input = self.frame.get_by_label("Material")
        self.go_button = self.frame.get_by_role("button", name="Go")

    def available_stock(self, material: str) -> int:
        """Search for the material and return its Unrestricted stock from the table."""
        self.material_input.fill(material)
        self.go_button.click()
        row = self.frame.get_by_role("row").filter(has_text=material)
        # Waits for the results to render; the app may clear the table first while it loads
        expect(row).to_be_visible()
        cell = row.get_by_role("cell").nth(UNRESTRICTED_COLUMN)
        return int(cell.inner_text().strip())
