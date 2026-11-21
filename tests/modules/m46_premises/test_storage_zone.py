"""Tests for M46 Premises — storage_zone."""

from __future__ import annotations

import unittest

from modules.m46_premises.storage_zone import StorageZone


class StorageZoneTests(unittest.TestCase):
    def test_add_and_remove(self) -> None:
        zone = StorageZone("Cold Room", "cold", "100")
        zone.add_item("veg", "60")
        zone.remove_item("veg", "10")
        self.assertEqual(zone.stored_quantity, 50)
        self.assertEqual(len(zone), 1)

    def test_exceeds_capacity_raises(self) -> None:
        zone = StorageZone("Cold Room", "cold", "100")
        with self.assertRaises(ValueError):
            zone.add_item("veg", "101")

    def test_remove_more_than_stored_raises(self) -> None:
        zone = StorageZone("Cold Room", "cold", "100")
        zone.add_item("veg", "10")
        with self.assertRaises(ValueError):
            zone.remove_item("veg", "11")


if __name__ == "__main__":
    unittest.main()
