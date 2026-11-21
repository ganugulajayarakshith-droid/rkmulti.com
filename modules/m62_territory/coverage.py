"""M62 Territory & Service Areas — coverage.

Purpose
-------
Coverage map: registers delivery zones against service areas and indexes
pincodes/cities so a zone can be found for a location.

Boundary
--------
* Indexing + lookup only.

Code → tests/modules/m62_territory/test_coverage.py · 🔒 locked (M62).
"""

from __future__ import annotations

from typing import Dict, List, Optional

from modules.m62_territory.delivery_zone import DeliveryZone
from modules.m62_territory.service_area import ServiceArea


class CoverageMap:
    def __init__(self) -> None:
        self._zones: Dict[str, DeliveryZone] = {}
        self._pincode_index: Dict[str, List[str]] = {}
        self._city_index: Dict[str, List[str]] = {}

    def register(self, zone: DeliveryZone, area: ServiceArea) -> DeliveryZone:
        if zone.zone_id in self._zones:
            raise ValueError(f"COV-0001: zone already registered {zone.zone_id!r}")
        self._zones[zone.zone_id] = zone
        for pincode in area.pincodes():
            self._pincode_index.setdefault(pincode, []).append(zone.zone_id)
        for city in area.cities():
            self._city_index.setdefault(city, []).append(zone.zone_id)
        return zone

    def zone(self, zone_id: str) -> Optional[DeliveryZone]:
        return self._zones.get(zone_id)

    def zones_for_pincode(self, pincode: str) -> List[str]:
        return list(self._pincode_index.get(pincode.strip(), []))

    def zones_for_city(self, city: str) -> List[str]:
        return list(self._city_index.get(city.strip().lower(), []))

    def find_zone(self, *, pincode: Optional[str] = None, city: Optional[str] = None) -> Optional[str]:
        if pincode:
            zones = self.zones_for_pincode(pincode)
            if zones:
                return zones[0]
        if city:
            zones = self.zones_for_city(city)
            if zones:
                return zones[0]
        return None

    def active_zones(self) -> List[str]:
        return [zone.zone_id for zone in self._zones.values() if zone.is_active]

    def __len__(self) -> int:
        return len(self._zones)
