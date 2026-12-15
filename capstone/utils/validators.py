import re

PO_PATTERN = re.compile(r"45[0-9]{8}")

def po_number_is_valid(po) -> bool:
    """Returns True only for 10-digit strings starting with 45.
    """
    if not isinstance(po, str):
        return False
    return PO_PATTERN.fullmatch(po) is not None
