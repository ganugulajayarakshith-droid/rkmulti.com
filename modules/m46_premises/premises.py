"""M46 Premises — premises.

Purpose
-------
A physical premises record (shop, godown, cold storage, water plant room,
laundry area, dehydration unit) with area and address.

Boundary
--------
* Premises master data only. Layout / rent / documents live in their own files.

Code → tests/modules/m46_premises/test_premises.py · 🔒 locked (M46).
"""

from __future__ import annotations

import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict

_PREMISES_TYPES = {
    "shop",
    "godown",
    "cold_storage",
    "water_plant_room",
    "laundry_area",
    "dehydration_unit",
}


class Premises:
    """A physical premises record."""

    def __init__(self, name: str, premises_type: str, *, address: str = "", area_sqft: object = "0") -> None:
        if not name.strip():
            raise ValueError("PRM-0001: name cannot be empty")
        if premises_type not in _PREMISES_TYPES:
            raise ValueError(f"PRM-0002: invalid premises_type {premises_type!r}")
        self.premises_id = uuid.uuid4().hex
        self.name = name.strip()
        self.premises_type = premises_type
        self.address = address.strip()
        self.area_sqft = self._dec(area_sqft)

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"PRM-0003: invalid decimal {value!r}") from exc

    def to_dict(self) -> Dict[str, Any]:
        return {
            "premises_id": self.premises_id,
            "name": self.name,
            "premises_type": self.premises_type,
            "address": self.address,
            "area_sqft": str(self.area_sqft),
        }
