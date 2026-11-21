"""M62 Territory & Service Areas — delivery_zone_service.

Purpose
-------
Orchestrates territory setup and delivery routing: registers M46 Premises as
branch origins, delivery zones, and plans routes via M21 RoutePlanner.

Boundary
--------
* Orchestration only. Data/calculation lives in sibling files.

Code → tests/modules/m62_territory/test_delivery_zone_service.py · 🔒 locked (M62).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

from modules.m20_delivery.delivery import Delivery
from modules.m20_delivery.delivery_address import DeliveryAddress
from modules.m21_delivery_intelligence.route_planner import RoutePlanner
from modules.m46_premises.premises import Premises
from modules.m62_territory.coverage import CoverageMap
from modules.m62_territory.delivery_zone import DeliveryZone
from modules.m62_territory.service_area import ServiceArea
from modules.m62_territory.serviceability import ServiceabilityChecker


class DeliveryZoneService:
    def __init__(self, coverage: Optional[CoverageMap] = None) -> None:
        self._coverage = coverage if coverage is not None else CoverageMap()
        self._checker = ServiceabilityChecker(self._coverage)
        self._premises: Dict[str, Premises] = {}
        self._routes: Dict[str, RoutePlanner] = {}

    def register_premises(self, branch_code: str, name: str, *, premises_type: str = "shop", address: str = "", area_sqft: object = "0") -> Premises:
        if not branch_code.strip():
            raise ValueError("DZS-0001: branch_code cannot be empty")
        premises = Premises(name, premises_type, address=address, area_sqft=area_sqft)
        self._premises[branch_code.strip()] = premises
        return premises

    def register_zone(self, zone: DeliveryZone, area: ServiceArea) -> DeliveryZone:
        return self._coverage.register(zone, area)

    def route_planner(self, zone_id: str) -> RoutePlanner:
        if zone_id not in self._routes:
            self._routes[zone_id] = RoutePlanner()
        return self._routes[zone_id]

    def add_stop(self, zone_id: str, stop_id: str, x: float, y: float) -> None:
        self.route_planner(zone_id).add_stop(stop_id, x, y)

    def plan_route(self, zone_id: str, start: Tuple[float, float] = (0.0, 0.0)) -> List[str]:
        return self.route_planner(zone_id).plan(start)

    def is_serviceable(self, address: DeliveryAddress) -> bool:
        return self._checker.is_serviceable(address)

    def zone_for(self, address: DeliveryAddress) -> Optional[str]:
        return self._checker.zone_for(address)

    def assign_delivery(self, delivery: Delivery) -> Optional[str]:
        if delivery.address is None:
            return None
        return self._checker.zone_for(delivery.address)
