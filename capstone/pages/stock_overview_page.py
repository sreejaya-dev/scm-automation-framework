from playwright.sync_api import Page, expect

UNRESTRICTED_COLUMN = 3  # Material, Description, Plant, Unrestricted, Reserved, ATP


class StockOverviewPage:
    def __init__(self, page: Page):
        self.frame = page.frame_locator("#appFrame")
        self.material_input = self.frame.get_by_label("Material")
        self.go_button = self.frame.get_by_role("button", name="Go")

    def available_stock(self, material: str) -> int:
        """Search for the material and return its Unrestricted stock from the table."""
        self.material_input.fill(material)
        self.go_button.click()
        row = self.frame.get_by_role("row").filter(has_text=material)
        expect(row).to_be_visible()
        cell = row.get_by_role("cell").nth(UNRESTRICTED_COLUMN)
        return int(cell.inner_text().strip())
