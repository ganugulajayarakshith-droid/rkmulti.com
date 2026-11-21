"""M62 Territory & Service Areas — delivery_zone.

Purpose
-------
A delivery zone served by a branch, linked to a service area, with a delivery
radius and SLA.

Boundary
--------
* Reference data + validation. Distance uses Decimal.

Code → tests/modules/m62_territory/test_delivery_zone.py · 🔒 locked (M62).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict

_PAISE = Decimal("0.01")


class DeliveryZone:
    def __init__(
        self,
        zone_id: str,
        branch_code: str,
        service_area_id: str,
        *,
        radius_km: object = "0",
        sla_days: int = 1,
        is_active: bool = True,
    ) -> None:
        if not zone_id.strip():
            raise ValueError("DZ-0001: zone_id cannot be empty")
        if not branch_code.strip():
            raise ValueError("DZ-0002: branch_code cannot be empty")
        if not service_area_id.strip():
            raise ValueError("DZ-0003: service_area_id cannot be empty")
        radius = Decimal(str(radius_km))
        if radius < 0:
            raise ValueError("DZ-0004: radius_km cannot be negative")
        if sla_days < 0:
            raise ValueError("DZ-0005: sla_days cannot be negative")
        self.zone_id = zone_id.strip()
        self.branch_code = branch_code.strip()
        self.service_area_id = service_area_id.strip()
        self.radius_km = radius
        self.sla_days = sla_days
        self.is_active = is_active

    def to_dict(self) -> Dict[str, Any]:
        return {
            "zone_id": self.zone_id,
            "branch_code": self.branch_code,
            "service_area_id": self.service_area_id,
            "radius_km": str(self.radius_km),
            "sla_days": self.sla_days,
            "is_active": self.is_active,
        }
