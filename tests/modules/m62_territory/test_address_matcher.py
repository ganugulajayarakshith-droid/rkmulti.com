"""Tests for M62 Territory & Service Areas — address_matcher."""

from __future__ import annotations

import unittest

from modules.m20_delivery.delivery_address import DeliveryAddress
from modules.m62_territory.address_matcher import AddressMatcher
from modules.m62_territory.coverage import CoverageMap
from modules.m62_territory.delivery_zone import DeliveryZone
from modules.m62_territory.service_area import ServiceArea


class AddressMatcherTests(unittest.TestCase):
    def setUp(self) -> None:
        coverage = CoverageMap()
        coverage.register(DeliveryZone("Z1", "B001", "A1"), ServiceArea("A1", "West", pincodes=["500001"], cities=["Hyderabad"]))
        self.matcher = AddressMatcher(coverage)

    def test_match_by_pincode(self) -> None:
        address = DeliveryAddress("AD1", "C1", "1 Main St", pincode="500001")
        self.assertEqual(self.matcher.match(address), "Z1")

    def test_match_by_city_fallback(self) -> None:
        address = DeliveryAddress("AD1", "C1", "1 Main St", city="Hyderabad", pincode="999999")
        self.assertEqual(self.matcher.match(address), "Z1")

    def test_no_match(self) -> None:
        address = DeliveryAddress("AD1", "C1", "1 Main St", pincode="999999", city="Pune")
        self.assertIsNone(self.matcher.match(address))


if __name__ == "__main__":
    unittest.main()
