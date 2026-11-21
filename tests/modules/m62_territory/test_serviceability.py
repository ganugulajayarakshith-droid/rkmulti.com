"""Tests for M62 Territory & Service Areas — serviceability."""

from __future__ import annotations

import unittest

from modules.m20_delivery.delivery_address import DeliveryAddress
from modules.m62_territory.coverage import CoverageMap
from modules.m62_territory.delivery_zone import DeliveryZone
from modules.m62_territory.service_area import ServiceArea
from modules.m62_territory.serviceability import ServiceabilityChecker


class ServiceabilityCheckerTests(unittest.TestCase):
    def setUp(self) -> None:
        coverage = CoverageMap()
        coverage.register(DeliveryZone("Z1", "B001", "A1"), ServiceArea("A1", "West", pincodes=["500001"]))
        coverage.register(DeliveryZone("Z2", "B002", "A2", is_active=False), ServiceArea("A2", "East", pincodes=["500032"]))
        self.checker = ServiceabilityChecker(coverage)

    def test_serviceable(self) -> None:
        address = DeliveryAddress("AD1", "C1", "1 Main St", pincode="500001")
        self.assertTrue(self.checker.is_serviceable(address))

    def test_inactive_zone_not_serviceable(self) -> None:
        address = DeliveryAddress("AD1", "C1", "1 Main St", pincode="500032")
        self.assertFalse(self.checker.is_serviceable(address))

    def test_no_coverage_not_serviceable(self) -> None:
        address = DeliveryAddress("AD1", "C1", "1 Main St", pincode="999999")
        self.assertFalse(self.checker.is_serviceable(address))

    def test_zone_for(self) -> None:
        address = DeliveryAddress("AD1", "C1", "1 Main St", pincode="500001")
        self.assertEqual(self.checker.zone_for(address), "Z1")


if __name__ == "__main__":
    unittest.main()
