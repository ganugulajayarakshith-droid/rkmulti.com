"""M47 Equipment — equipment.

Purpose
-------
An equipment / fixed asset record (scale, RO plant, dryer, washing machine,
vehicle) with serial and purchase cost.

Boundary
--------
* Asset master data only. Depreciation / service / logs live in their own files.

Code → tests/modules/m47_equipment/test_equipment.py · 🔒 locked (M47).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional

_EQUIPMENT_TYPES = {"scale", "ro_plant", "dryer", "washing_machine", "vehicle", "other"}


class Equipment:
    """A fixed asset record."""

    def __init__(
        self,
        name: str,
        equipment_type: str,
        cost: object,
        *,
        serial_number: str = "",
        purchase_date: Optional[dt.date] = None,
    ) -> None:
        if not name.strip():
            raise ValueError("EQP-0001: name cannot be empty")
        if equipment_type not in _EQUIPMENT_TYPES:
            raise ValueError(f"EQP-0002: invalid equipment_type {equipment_type!r}")
        cost_dec = self._dec(cost)
        if cost_dec < 0:
            raise ValueError("EQP-0003: cost cannot be negative")
        self.equipment_id = uuid.uuid4().hex
        self.name = name.strip()
        self.equipment_type = equipment_type
        self.cost = cost_dec
        self.serial_number = serial_number.strip()
        self.purchase_date = purchase_date

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"EQP-0004: invalid decimal {value!r}") from exc

    def to_dict(self) -> Dict[str, Any]:
        return {
            "equipment_id": self.equipment_id,
            "name": self.name,
            "equipment_type": self.equipment_type,
            "cost": str(self.cost),
            "serial_number": self.serial_number,
            "purchase_date": self.purchase_date.isoformat() if self.purchase_date else None,
        }
