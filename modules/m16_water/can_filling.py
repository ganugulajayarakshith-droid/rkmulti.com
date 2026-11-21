"""M16 Water Operations — can_filling.

Purpose
-------
A can-filling run: cans filled from a batch with total litres.

Boundary
--------
* Filling data. Volume uses Decimal.

Code → tests/modules/m16_water/test_can_filling.py · 🔒 locked (M16).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict


class CanFilling:
    def __init__(self, fill_id: str, batch_id: str, *, cans_filled: object, can_capacity_litres: object = Decimal("20")) -> None:
        if not fill_id.strip():
            raise ValueError("CF-0001: fill_id cannot be empty")
        if not batch_id.strip():
            raise ValueError("CF-0002: batch_id cannot be empty")
        cans = Decimal(str(cans_filled))
        capacity = Decimal(str(can_capacity_litres))
        if cans < 0 or capacity < 0:
            raise ValueError("CF-0003: values must be >= 0")
        self.fill_id = fill_id.strip()
        self.batch_id = batch_id.strip()
        self.cans_filled = cans
        self.can_capacity_litres = capacity

    @property
    def total_litres(self) -> Decimal:
        return self.cans_filled * self.can_capacity_litres

    def to_dict(self) -> Dict[str, Any]:
        return {
            "fill_id": self.fill_id,
            "batch_id": self.batch_id,
            "cans_filled": str(self.cans_filled),
            "can_capacity_litres": str(self.can_capacity_litres),
            "total_litres": str(self.total_litres),
        }
