"""M62 Territory & Service Areas — serviceability.

Purpose
-------
Checks whether an M20 DeliveryAddress is serviceable by matching it to an
active delivery zone.

Boundary
--------
* Coverage + activeness check only.

Code → tests/modules/m62_territory/test_serviceability.py · 🔒 locked (M62).
"""

from __future__ import annotations

from typing import Optional

from modules.m20_delivery.delivery_address import DeliveryAddress
from modules.m62_territory.address_matcher import AddressMatcher
from modules.m62_territory.coverage import CoverageMap


class ServiceabilityChecker:
    def __init__(self, coverage: Optional[CoverageMap] = None) -> None:
        self._coverage = coverage if coverage is not None else CoverageMap()
        self._matcher = AddressMatcher(self._coverage)

    def zone_for(self, address: DeliveryAddress) -> Optional[str]:
        return self._matcher.match(address)

    def is_serviceable(self, address: DeliveryAddress) -> bool:
        zone_id = self.zone_for(address)
        if zone_id is None:
            return False
        zone = self._coverage.zone(zone_id)
        return zone is not None and zone.is_active
