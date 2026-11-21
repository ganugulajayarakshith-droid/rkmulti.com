"""M62 Territory & Geospatial Management — persistence-aware service.

Persists service areas and delivery zones, then rebuilds a coverage map to
answer serviceability queries. Business rules are delegated to
``modules.m62_territory``; state is persisted through
``core.repositories.TerritoryRepository``.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from sqlalchemy.orm import Session

from core.repositories import TerritoryRepository
from modules.m20_delivery.delivery_address import DeliveryAddress
from modules.m62_territory.coverage import CoverageMap
from modules.m62_territory.delivery_zone import DeliveryZone
from modules.m62_territory.service_area import ServiceArea
from modules.m62_territory.serviceability import ServiceabilityChecker


class TerritoryManagementService:
    def __init__(self, session: Session) -> None:
        self.session = session
        self.repo = TerritoryRepository(session)

    # -- service areas ------------------------------------------------------
    def create_area(
        self,
        area_id: str,
        name: str,
        *,
        pincodes: Optional[List[str]] = None,
        cities: Optional[List[str]] = None,
    ) -> Dict[str, Any]:
        area = ServiceArea(area_id, name, pincodes=pincodes, cities=cities)
        self.repo.add_area(area.area_id, area.name, pincodes=area.pincodes(), cities=area.cities())
        return area.to_dict()

    def list_areas(self) -> List[Dict[str, Any]]:
        return [row.to_dict() for row in self.repo.list_areas()]

    def get_area(self, area_id: str) -> Optional[Dict[str, Any]]:
        row = self.repo.get_area(area_id)
        return row.to_dict() if row else None

    # -- delivery zones -----------------------------------------------------
    def create_zone(
        self,
        zone_id: str,
        branch_code: str,
        service_area_id: str,
        *,
        radius_km: object = "0",
        sla_days: int = 1,
        is_active: bool = True,
    ) -> Dict[str, Any]:
        zone = DeliveryZone(
            zone_id, branch_code, service_area_id, radius_km=radius_km, sla_days=sla_days, is_active=is_active
        )
        self.repo.add_zone(
            zone.zone_id,
            zone.branch_code,
            zone.service_area_id,
            radius_km=zone.radius_km,
            sla_days=zone.sla_days,
            is_active=zone.is_active,
        )
        return zone.to_dict()

    def list_zones(self) -> List[Dict[str, Any]]:
        return [row.to_dict() for row in self.repo.list_zones()]

    def get_zone(self, zone_id: str) -> Optional[Dict[str, Any]]:
        row = self.repo.get_zone(zone_id)
        return row.to_dict() if row else None

    # -- coverage & serviceability ------------------------------------------
    def active_zones(self) -> List[str]:
        return [row.zone_id for row in self.repo.list_zones() if row.is_active]

    def serviceability(self, *, pincode: Optional[str] = None, city: Optional[str] = None) -> Dict[str, Any]:
        checker = ServiceabilityChecker(self._coverage())
        address = DeliveryAddress("addr", "", "query", pincode=pincode or "", city=city or "")
        zone_id = checker.zone_for(address)
        return {"serviceable": checker.is_serviceable(address), "zone_id": zone_id}

    def _coverage(self) -> CoverageMap:
        coverage = CoverageMap()
        for zone_row in self.repo.list_zones():
            area_row = self.repo.get_area(zone_row.service_area_id)
            if area_row is None:
                continue
            zone = DeliveryZone(
                zone_row.zone_id,
                zone_row.branch_code,
                zone_row.service_area_id,
                radius_km=zone_row.radius_km,
                sla_days=zone_row.sla_days,
                is_active=zone_row.is_active,
            )
            area = ServiceArea(area_row.area_id, area_row.name, pincodes=area_row.pincodes, cities=area_row.cities)
            coverage.register(zone, area)
        return coverage
