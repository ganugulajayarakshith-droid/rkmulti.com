"""M46 Premises — premises_layout.

Purpose
-------
Defines named zones within a premises and enforces that allocated zone area
never exceeds the premises total area.

Boundary
--------
* Layout allocation only. No rent / storage movement.

Code → tests/modules/m46_premises/test_premises_layout.py · 🔒 locked (M46).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict

from modules.m46_premises.premises import Premises


class PremisesLayout:
    """Zones allocated within a premises."""

    def __init__(self, premises: Premises) -> None:
        if not isinstance(premises, Premises):
            raise TypeError("PLY-0001: expected Premises")
        self.premises = premises
        self._zones: Dict[str, Decimal] = {}

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"PLY-0002: invalid decimal {value!r}") from exc

    def add_zone(self, name: str, area_sqft: object) -> None:
        if not name.strip():
            raise ValueError("PLY-0003: zone name cannot be empty")
        area = self._dec(area_sqft)
        if area < 0:
            raise ValueError("PLY-0004: area cannot be negative")
        if sum(self._zones.values(), Decimal("0")) + area > self.premises.area_sqft:
            raise ValueError("PLY-0005: zone area exceeds premises area")
        self._zones[name.strip()] = area

    @property
    def allocated_area(self) -> Decimal:
        return sum(self._zones.values(), Decimal("0"))

    @property
    def free_area(self) -> Decimal:
        return self.premises.area_sqft - self.allocated_area

    def zones(self) -> Dict[str, str]:
        return {name: str(area) for name, area in self._zones.items()}

    def to_dict(self) -> Dict[str, Any]:
        return {
            "premises": self.premises.to_dict(),
            "zones": self.zones(),
            "allocated_area": str(self.allocated_area),
            "free_area": str(self.free_area),
        }

    def __len__(self) -> int:
        return len(self._zones)
