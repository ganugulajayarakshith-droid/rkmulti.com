"""M16 Water Operations — water_source.

Purpose
-------
Water source (borewell/municipal/tanker) with TDS reference.

Boundary
--------
* Reference data only. TDS uses Decimal.

Code → tests/modules/m16_water/test_water_source.py · 🔒 locked (M16).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Optional

_VALID_TYPES = {"borewell", "municipal", "tanker", "river"}


class WaterSource:
    def __init__(self, source_id: str, name: str, *, source_type: str = "borewell", tds: Optional[object] = None) -> None:
        if not source_id.strip():
            raise ValueError("WS-0001: source_id cannot be empty")
        if not name.strip():
            raise ValueError("WS-0002: name cannot be empty")
        if source_type not in _VALID_TYPES:
            raise ValueError(f"WS-0003: invalid source_type {source_type!r}")
        self.source_id = source_id.strip()
        self.name = name.strip()
        self.source_type = source_type
        self.tds = Decimal(str(tds)) if tds is not None else None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "source_id": self.source_id,
            "name": self.name,
            "source_type": self.source_type,
            "tds": str(self.tds) if self.tds is not None else None,
        }
