"""Tests for M62 Territory & Service Areas — delivery_zone_service."""

from __future__ import annotations

import unittest

from modules.m20_delivery.delivery import Delivery
from modules.m20_delivery.delivery_address import DeliveryAddress
from modules.m62_territory.delivery_zone import DeliveryZone
from modules.m62_territory.delivery_zone_service import DeliveryZoneService
from modules.m62_territory.service_area import ServiceArea


class DeliveryZoneServiceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.service = DeliveryZoneService()
        self.service.register_premises("B001", "Main Shop", address="Hyderabad")
        self.service.register_zone(
            DeliveryZone("Z1", "B001", "A1"),
            ServiceArea("A1", "West", pincodes=["500001"], cities=["Hyderabad"]),
        )

    def test_register_premises(self) -> None:
        self.assertEqual(self.service._premises["B001"].name, "Main Shop")

    def test_assign_delivery(self) -> None:
        address = DeliveryAddress("AD1", "C1", "1 Main St", pincode="500001")
        delivery = Delivery(None, "O1", "C1", address=address)
        self.assertEqual(self.service.assign_delivery(delivery), "Z1")

    def test_assign_delivery_without_address(self) -> None:
        delivery = Delivery(None, "O1", "C1")
        self.assertIsNone(self.service.assign_delivery(delivery))

    def test_route_planning(self) -> None:
        self.service.add_stop("Z1", "s1", 0.0, 1.0)
        self.service.add_stop("Z1", "s2", 0.0, 3.0)
        self.assertEqual(self.service.plan_route("Z1"), ["s1", "s2"])

    def test_is_serviceable(self) -> None:
        address = DeliveryAddress("AD1", "C1", "1 Main St", pincode="500001")
        self.assertTrue(self.service.is_serviceable(address))


if __name__ == "__main__":
    unittest.main()
