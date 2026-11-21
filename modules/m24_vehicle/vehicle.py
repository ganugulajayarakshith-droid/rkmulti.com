"""M24 Vehicle / Transport — vehicle.

Purpose
-------
A vehicle with capacity and status.

Boundary
--------
* Vehicle data.

Code → tests/modules/m24_vehicle/test_vehicle.py · 🔒 locked (M24).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Optional


class Vehicle:
    def __init__(self, vehicle_id: str, registration_number: str, *, vehicle_type: str = "van", capacity: object = None, status: str = "active") -> None:
        if not vehicle_id.strip():
            raise ValueError("VEH-0001: vehicle_id cannot be empty")
        if not registration_number.strip():
            raise ValueError("VEH-0002: registration_number cannot be empty")
        self.vehicle_id = vehicle_id.strip()
        self.registration_number = registration_number.strip()
        self.vehicle_type = vehicle_type
        self.capacity = Decimal(str(capacity)) if capacity is not None else None
        self.status = status

    def to_dict(self) -> Dict[str, Any]:
        return {
            "vehicle_id": self.vehicle_id,
            "registration_number": self.registration_number,
            "vehicle_type": self.vehicle_type,
            "capacity": str(self.capacity) if self.capacity is not None else None,
            "status": self.status,
        }
