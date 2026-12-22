import pytest

from pages import STOCK_OVERVIEW, LaunchpadPage, StockOverviewPage


@pytest.mark.stock
@pytest.mark.parametrize("material", ["MAT-1001", "MAT-1002", "MAT-1003"])
def test_unrestricted_stock_matches_material_master(signed_in, materials, material):
    expected = {m.number: m for m in materials}[material].stock

    LaunchpadPage(signed_in).open(STOCK_OVERVIEW)
    actual = StockOverviewPage(signed_in).available_stock(material)

    assert actual == expected
