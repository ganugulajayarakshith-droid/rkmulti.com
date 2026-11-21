"""M47 Equipment — warranty.

Purpose
-------
Equipment warranty coverage: active window and remaining days.

Boundary
--------
* Warranty date math only. Claims live elsewhere.

Code → tests/modules/m47_equipment/test_warranty.py · 🔒 locked (M47).
"""

from __future__ import annotations

import datetime as dt
from typing import Any, Dict


class Warranty:
    """Equipment warranty coverage window."""

    def __init__(self, equipment_id: str, start_date: dt.date, months: int) -> None:
        if not equipment_id.strip():
            raise ValueError("WRN-0001: equipment_id cannot be empty")
        if months <= 0:
            raise ValueError("WRN-0002: months must be positive")
        self.equipment_id = equipment_id.strip()
        self.start_date = start_date
        self.months = months

    def end_date(self) -> dt.date:
        year = self.start_date.year + (self.start_date.month - 1 + self.months) // 12
        month = (self.start_date.month - 1 + self.months) % 12 + 1
        day = min(self.start_date.day, 28 if month == 2 else 30 if month in (4, 6, 9, 11) else 31)
        return dt.date(year, month, day)

    def is_active(self, on: dt.date) -> bool:
        return self.start_date <= on <= self.end_date()

    def days_remaining(self, on: dt.date) -> int:
        if not self.is_active(on):
            return 0
        return (self.end_date() - on).days

    def to_dict(self) -> Dict[str, Any]:
        return {
            "equipment_id": self.equipment_id,
            "start_date": self.start_date.isoformat(),
            "months": self.months,
            "end_date": self.end_date().isoformat(),
        }
