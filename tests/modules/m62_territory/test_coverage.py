"""Tests for M62 Territory & Service Areas — coverage."""

from __future__ import annotations

import unittest

from modules.m62_territory.coverage import CoverageMap
from modules.m62_territory.delivery_zone import DeliveryZone
from modules.m62_territory.service_area import ServiceArea


class CoverageMapTests(unittest.TestCase):
    def setUp(self) -> None:
        self.coverage = CoverageMap()
        area = ServiceArea("A1", "West", pincodes=["500001"], cities=["Hyderabad"])
        self.coverage.register(DeliveryZone("Z1", "B001", "A1"), area)

    def test_find_by_pincode(self) -> None:
        self.assertEqual(self.coverage.find_zone(pincode="500001"), "Z1")

    def test_find_by_city(self) -> None:
        self.assertEqual(self.coverage.find_zone(city="hyderabad"), "Z1")

    def test_find_none(self) -> None:
        self.assertIsNone(self.coverage.find_zone(pincode="999999"))

    def test_duplicate_zone_raises(self) -> None:
        area = ServiceArea("A2", "East", pincodes=["500032"])
        with self.assertRaises(ValueError):
            self.coverage.register(DeliveryZone("Z1", "B002", "A2"), area)

    def test_active_zones(self) -> None:
        area = ServiceArea("A2", "East", pincodes=["500032"])
        self.coverage.register(DeliveryZone("Z2", "B002", "A2", is_active=False), area)
        self.assertEqual(self.coverage.active_zones(), ["Z1"])


if __name__ == "__main__":
    unittest.main()
