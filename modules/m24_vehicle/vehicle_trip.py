"""M24 Vehicle / Transport — vehicle_trip.

Purpose
-------
A vehicle trip with distance.

Boundary
--------
* Trip data. Distance uses Decimal.

Code → tests/modules/m24_vehicle/test_vehicle_trip.py · 🔒 locked (M24).
"""

from __future__ import annotations

import uuid
from decimal import Decimal
from typing import Any, Dict, Optional


class VehicleTrip:
    def __init__(self, trip_id: Optional[str], vehicle_id: str, *, driver_id: Optional[str] = None, distance_km: object = None, start_time: Optional[str] = None, end_time: Optional[str] = None) -> None:
        if not vehicle_id.strip():
            raise ValueError("VT-0001: vehicle_id cannot be empty")
        self.trip_id = trip_id or uuid.uuid4().hex
        self.vehicle_id = vehicle_id.strip()
        self.driver_id = driver_id
        self.distance_km = Decimal(str(distance_km)) if distance_km is not None else None
        self.start_time = start_time
        self.end_time = end_time

    def to_dict(self) -> Dict[str, Any]:
        return {
            "trip_id": self.trip_id,
            "vehicle_id": self.vehicle_id,
            "driver_id": self.driver_id,
            "distance_km": str(self.distance_km) if self.distance_km is not None else None,
        }
