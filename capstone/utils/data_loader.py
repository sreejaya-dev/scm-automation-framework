"""The only place test data is read from.

Each flow has one file: data/<flow>.json, holding a JSON object. Tests ask for a
flow by name, e.g. load_flow("purchase_orders")["created"].
"""
import json
from dataclasses import dataclass
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"


def load_flow(flow):
    """Return the data for one flow as a dict. A missing or malformed file raises."""
    path = DATA_DIR / f"{flow}.json"
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError(f"{path}: top-level JSON must be an object, got {type(data).__name__}")
    return data


@dataclass(frozen=True)
class Material:
    number: str
    plant: str
    stock: int

    def is_available(self, qty):
        """True when stock covers the requested quantity."""
        return self.stock >= qty


def _parse(index, record):
    """Return a Material, or raise ValueError describing what is wrong with the record."""
    if not isinstance(record, dict):
        raise ValueError(f"record {index}: expected an object, got {type(record).__name__}")
    for field in ("number", "plant"):
        if not isinstance(record.get(field), str):
            raise ValueError(f"record {index}: '{field}' must be a string, got {record.get(field)!r}")
    stock = record.get("stock")
    if not isinstance(stock, int) or isinstance(stock, bool):
        raise ValueError(f"record {index}: 'stock' must be an integer, got {stock!r}")
    return Material(number=record["number"], plant=record["plant"], stock=stock)


def load_materials():
    """Return (materials, errors) from the stock flow.

    Valid records become Material objects. Invalid records are skipped and described
    in errors.
    """
    records = load_flow("stock")["materials"]
    if not isinstance(records, list):
        raise ValueError(f"stock.json: 'materials' must be a list, got {type(records).__name__}")

    materials, errors = [], []
    for index, record in enumerate(records):
        try:
            materials.append(_parse(index, record))
        except ValueError as exc:
            errors.append(str(exc))
    return materials, errors
