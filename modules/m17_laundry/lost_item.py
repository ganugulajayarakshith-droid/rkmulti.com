"""M17 Laundry Operations — lost_item.

Purpose
-------
A lost-garment record with optional compensation.

Boundary
--------
* Lost-item data. Money uses Decimal.

Code → tests/modules/m17_laundry/test_lost_item.py · 🔒 locked (M17).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Optional

_VALID_STATUS = {"lost", "found", "resolved"}


class LostItem:
    def __init__(self, item_id: str, garment_id: str, *, compensation: object = None, status: str = "lost") -> None:
        if not item_id.strip():
            raise ValueError("LI-0001: item_id cannot be empty")
        if not garment_id.strip():
            raise ValueError("LI-0002: garment_id cannot be empty")
        if status not in _VALID_STATUS:
            raise ValueError(f"LI-0003: invalid status {status!r}")
        self.item_id = item_id.strip()
        self.garment_id = garment_id.strip()
        self.compensation = Decimal(str(compensation)) if compensation is not None else None
        self.status = status

    def resolve(self) -> None:
        self.status = "resolved"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "item_id": self.item_id,
            "garment_id": self.garment_id,
            "compensation": str(self.compensation) if self.compensation is not None else None,
            "status": self.status,
        }
