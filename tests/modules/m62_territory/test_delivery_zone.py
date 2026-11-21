"""Tests for M62 Territory & Service Areas — delivery_zone."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m62_territory.delivery_zone import DeliveryZone


class DeliveryZoneTests(unittest.TestCase):
    def test_create(self) -> None:
        zone = DeliveryZone("Z1", "B001", "A1", radius_km="5", sla_days=2)
        self.assertEqual(zone.radius_km, Decimal("5"))
        self.assertEqual(zone.sla_days, 2)
        self.assertTrue(zone.is_active)

    def test_negative_radius_raises(self) -> None:
        with self.assertRaises(ValueError):
            DeliveryZone("Z1", "B001", "A1", radius_km="-1")

    def test_negative_sla_raises(self) -> None:
        with self.assertRaises(ValueError):
            DeliveryZone("Z1", "B001", "A1", sla_days=-1)

    def test_empty_zone_id_raises(self) -> None:
        with self.assertRaises(ValueError):
            DeliveryZone("  ", "B001", "A1")


if __name__ == "__main__":
    unittest.main()
