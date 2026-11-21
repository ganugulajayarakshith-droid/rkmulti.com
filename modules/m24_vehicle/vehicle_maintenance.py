"""M24 Vehicle / Transport — vehicle_maintenance.

Purpose
-------
A maintenance record for a vehicle.

Boundary
--------
* Maintenance data. Money uses Decimal.

Code → tests/modules/m24_vehicle/test_vehicle_maintenance.py · 🔒 locked (M24).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal
from typing import Any, Dict, Optional, Union

DateLike = Union[dt.date, str]


def _coerce_date(value: Optional[DateLike]) -> Optional[dt.date]:
    if value is None:
        return None
    return value if isinstance(value, dt.date) else dt.date.fromisoformat(value)


class VehicleMaintenance:
    def __init__(self, maintenance_id: Optional[str], vehicle_id: str, *, maintenance_type: str = "service", cost: object = Decimal("0"), date: Optional[DateLike] = None) -> None:
        if not vehicle_id.strip():
            raise ValueError("VM-0001: vehicle_id cannot be empty")
        value = Decimal(str(cost))
        if value < 0:
            raise ValueError("VM-0002: cost must be >= 0")
        self.maintenance_id = maintenance_id or uuid.uuid4().hex
        self.vehicle_id = vehicle_id.strip()
        self.maintenance_type = maintenance_type
        self.cost = value
        self.date = _coerce_date(date)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "maintenance_id": self.maintenance_id,
            "vehicle_id": self.vehicle_id,
            "maintenance_type": self.maintenance_type,
            "cost": str(self.cost),
            "date": self.date.isoformat() if self.date else None,
        }
