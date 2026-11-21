"""M05 Product Catalog — product_unit.

Purpose
-------
Units of measure for products (kg, g, piece, dozen, litre, ml, can, …)
with weight/volume conversion.

Boundary
--------
* Data/reference only. Weighing logic lives in M10.

Code → tests/modules/m05_catalog/test_product_unit.py · 🔒 locked (M05).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from enum import Enum
from typing import List, Optional


class ProductUnit(str, Enum):
    KG = "kg"
    G = "g"
    PIECE = "piece"
    PACK = "pack"
    DOZEN = "dozen"
    LITRE = "litre"
    ML = "ml"
    CAN = "can"

    @classmethod
    def from_value(cls, value: object) -> Optional["ProductUnit"]:
        if isinstance(value, ProductUnit):
            return value
        if not isinstance(value, str):
            return None
        normalized = value.strip().lower()
        for member in cls:
            if member.value == normalized:
                return member
        return None

    @classmethod
    def parse(cls, value: object) -> "ProductUnit":
        member = cls.from_value(value)
        if member is None:
            raise ValueError(f"UNIT-0001: unknown unit {value!r}")
        return member

    @classmethod
    def is_valid(cls, value: object) -> bool:
        return cls.from_value(value) is not None

    @classmethod
    def all_values(cls) -> List[str]:
        return [m.value for m in cls]

    @property
    def label(self) -> str:
        return {
            ProductUnit.KG: "Kilogram",
            ProductUnit.G: "Gram",
            ProductUnit.PIECE: "Piece",
            ProductUnit.PACK: "Pack",
            ProductUnit.DOZEN: "Dozen",
            ProductUnit.LITRE: "Litre",
            ProductUnit.ML: "Millilitre",
            ProductUnit.CAN: "Can",
        }[self]


_WEIGHT_FACTORS = {ProductUnit.KG: Decimal("1000"), ProductUnit.G: Decimal("1")}
_VOLUME_FACTORS = {ProductUnit.LITRE: Decimal("1000"), ProductUnit.ML: Decimal("1")}


def convert_quantity(value: object, from_unit: str, to_unit: str) -> Decimal:
    """Convert a quantity between weight units or between volume units."""
    try:
        quantity = Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError):
        raise ValueError("UNIT-0002: quantity must be a number") from None
    src = ProductUnit.parse(from_unit)
    dst = ProductUnit.parse(to_unit)
    if src in _WEIGHT_FACTORS and dst in _WEIGHT_FACTORS:
        return quantity * _WEIGHT_FACTORS[src] / _WEIGHT_FACTORS[dst]
    if src in _VOLUME_FACTORS and dst in _VOLUME_FACTORS:
        return quantity * _VOLUME_FACTORS[src] / _VOLUME_FACTORS[dst]
    raise ValueError(f"UNIT-0003: cannot convert {src.value} to {dst.value}")
