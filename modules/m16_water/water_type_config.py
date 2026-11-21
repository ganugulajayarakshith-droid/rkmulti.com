"""M16 Water Operations — water_type_config.

Purpose
-------
Water type configuration (RO vs alkaline) with pH/TDS targets.

Boundary
--------
* Reference data only.

Code → tests/modules/m16_water/test_water_type_config.py · 🔒 locked (M16).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Optional


class WaterTypeConfig:
    def __init__(self, type_id: str, name: str, *, ph_target: Optional[object] = None, tds_target: Optional[object] = None) -> None:
        if not type_id.strip():
            raise ValueError("WTC-0001: type_id cannot be empty")
        if not name.strip():
            raise ValueError("WTC-0002: name cannot be empty")
        self.type_id = type_id.strip()
        self.name = name.strip()
        self.ph_target = Decimal(str(ph_target)) if ph_target is not None else None
        self.tds_target = Decimal(str(tds_target)) if tds_target is not None else None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "type_id": self.type_id,
            "name": self.name,
            "ph_target": str(self.ph_target) if self.ph_target is not None else None,
            "tds_target": str(self.tds_target) if self.tds_target is not None else None,
        }
