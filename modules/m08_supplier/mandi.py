"""M08 Supplier / Procurement — mandi.

Purpose
-------
Mandi (wholesale market) reference with location and commission rate.

Boundary
--------
* Reference data only. Commission rate uses Decimal.

Code → tests/modules/m08_supplier/test_mandi.py · 🔒 locked (M08).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Optional


class Mandi:
    def __init__(
        self,
        mandi_id: str,
        name: str,
        *,
        location: str = "",
        commission_rate: object = Decimal("0"),
    ) -> None:
        if not mandi_id.strip():
            raise ValueError("MND-0001: mandi_id cannot be empty")
        if not name.strip():
            raise ValueError("MND-0002: name cannot be empty")
        rate = Decimal(str(commission_rate))
        if rate < 0:
            raise ValueError("MND-0003: commission_rate cannot be negative")
        self.mandi_id = mandi_id.strip()
        self.name = name.strip()
        self.location = location
        self.commission_rate = rate

    def to_dict(self) -> Dict[str, Any]:
        return {
            "mandi_id": self.mandi_id,
            "name": self.name,
            "location": self.location,
            "commission_rate": str(self.commission_rate),
        }
