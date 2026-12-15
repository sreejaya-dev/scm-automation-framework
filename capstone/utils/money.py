def line_total(qty: int, unit_price: float) -> float:
    """Total for one order line, rounded to 2 decimals."""
    return round(qty * unit_price, 2)

# anywhere else
# from capstone.utils.money import line_total
# print(line_total(3, 433.33))