"""M24 Vehicle / Transport — vehicle_rental.

Purpose
-------
A vehicle rental record with duration and cost.

Boundary
--------
* Rental data. Money uses Decimal.

Code → tests/modules/m24_vehicle/test_vehicle_rental.py · 🔒 locked (M24).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal
from typing import Any, Dict, Optional, Union

DateLike = Union[dt.date, str]


def _coerce_date(value: DateLike) -> dt.date:
    return value if isinstance(value, dt.date) else dt.date.fromisoformat(value)


class VehicleRental:
    def __init__(self, rental_id: str, vehicle_id: str, *, start_date: DateLike, end_date: DateLike, cost: object = Decimal("0")) -> None:
        if not rental_id.strip():
            raise ValueError("VR-0001: rental_id cannot be empty")
        if not vehicle_id.strip():
            raise ValueError("VR-0002: vehicle_id cannot be empty")
        self.rental_id = rental_id.strip()
        self.vehicle_id = vehicle_id.strip()
        self.start_date = _coerce_date(start_date)
        self.end_date = _coerce_date(end_date)
        self.cost = Decimal(str(cost))

    def duration_days(self) -> int:
        return (self.end_date - self.start_date).days + 1

    def to_dict(self) -> Dict[str, Any]:
        return {
            "rental_id": self.rental_id,
            "vehicle_id": self.vehicle_id,
            "start_date": self.start_date.isoformat(),
            "end_date": self.end_date.isoformat(),
            "cost": str(self.cost),
        }
