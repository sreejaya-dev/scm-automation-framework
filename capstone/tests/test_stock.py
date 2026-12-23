import pytest

from pages import STOCK_OVERVIEW, LaunchpadPage, StockOverviewPage
from utils.data_loader import load_flow

CHECKED_MATERIALS = load_flow("stock")["checked_materials"]


@pytest.mark.stock
@pytest.mark.parametrize("material", CHECKED_MATERIALS)
def test_unrestricted_stock_matches_material_master(signed_in, materials, material):
    expected = {m.number: m for m in materials}[material].stock

    LaunchpadPage(signed_in).open(STOCK_OVERVIEW)
    actual = StockOverviewPage(signed_in).available_stock(material)

    assert actual == expected
