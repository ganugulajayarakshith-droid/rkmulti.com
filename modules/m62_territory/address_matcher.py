"""M62 Territory & Service Areas — address_matcher.

Purpose
-------
Matches an M20 DeliveryAddress to a delivery zone via pincode then city.

Boundary
--------
* Matching orchestration only.

Code → tests/modules/m62_territory/test_address_matcher.py · 🔒 locked (M62).
"""

from __future__ import annotations

from typing import Optional

from modules.m20_delivery.delivery_address import DeliveryAddress
from modules.m62_territory.coverage import CoverageMap


class AddressMatcher:
    def __init__(self, coverage: Optional[CoverageMap] = None) -> None:
        self._coverage = coverage if coverage is not None else CoverageMap()

    @property
    def coverage(self) -> CoverageMap:
        return self._coverage

    def match(self, address: DeliveryAddress) -> Optional[str]:
        if address.pincode:
            zone_id = self._coverage.find_zone(pincode=address.pincode)
            if zone_id is not None:
                return zone_id
        if address.city:
            zone_id = self._coverage.find_zone(city=address.city)
            if zone_id is not None:
                return zone_id
        return None
