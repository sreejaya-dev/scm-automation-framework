import json
from dataclasses import dataclass
from pathlib import Path

DEFAULT_PATH = Path(__file__).resolve().parents[2] / "data" / "materials.json"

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


def materials_that_can_supply(materials, qty):
    """Return the numbers of materials whose stock covers qty."""
    return [m.number for m in materials if m.is_available(qty)]


def load_materials(path=DEFAULT_PATH):
    """Return (materials, errors).

    Valid records become Material objects. Invalid records are skipped and described
    in errors. A missing file or malformed JSON raises, because nothing can be loaded.
    """
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list):
        raise ValueError(f"{path}: top-level JSON must be a list, got {type(data).__name__}")

    materials, errors = [], []
    for index, record in enumerate(data):
        try:
            materials.append(_parse(index, record))
        except ValueError as exc:
            errors.append(str(exc))
    return materials, errors


if __name__ == "__main__":
    materials, errors = load_materials()
    for m in materials:
        print(m)
    for e in errors:
        print("ERROR:", e)

    print("Can supply 50 units:", materials_that_can_supply(materials, 50))
