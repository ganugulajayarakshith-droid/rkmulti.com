"""M16 Water Operations — water_plant.

Purpose
-------
Water plant (RO/alkaline) reference with capacity and status.

Boundary
--------
* Reference data only.

Code → tests/modules/m16_water/test_water_plant.py · 🔒 locked (M16).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Optional


class WaterPlant:
    def __init__(self, plant_id: str, name: str, *, location: str = "", capacity_per_day: Optional[object] = None, status: str = "active") -> None:
        if not plant_id.strip():
            raise ValueError("WP-0001: plant_id cannot be empty")
        if not name.strip():
            raise ValueError("WP-0002: name cannot be empty")
        self.plant_id = plant_id.strip()
        self.name = name.strip()
        self.location = location
        self.capacity_per_day = Decimal(str(capacity_per_day)) if capacity_per_day is not None else None
        self.status = status

    def to_dict(self) -> Dict[str, Any]:
        return {
            "plant_id": self.plant_id,
            "name": self.name,
            "location": self.location,
            "capacity_per_day": str(self.capacity_per_day) if self.capacity_per_day is not None else None,
            "status": self.status,
        }
