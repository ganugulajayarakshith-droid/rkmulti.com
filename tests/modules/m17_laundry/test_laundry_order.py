"""Tests for M17 Laundry — laundry_order."""

from __future__ import annotations

import unittest

from modules.m17_laundry.garment_item import GarmentItem
from modules.m17_laundry.laundry_order import LaundryOrder


class LaundryOrderTests(unittest.TestCase):
    def test_create_and_status(self) -> None:
        order = LaundryOrder(None, "c1", items=[GarmentItem(None, "lo1", "shirt", "wash")])
        self.assertEqual(order.item_count, 1)
        order.set_status("washing")
        self.assertEqual(order.status, "washing")

    def test_invalid_status_raises(self) -> None:
        with self.assertRaises(ValueError):
            LaundryOrder(None, "c1", status="nope")


if __name__ == "__main__":
    unittest.main()
