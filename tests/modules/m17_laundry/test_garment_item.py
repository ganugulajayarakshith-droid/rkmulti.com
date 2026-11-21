"""Tests for M17 Laundry — garment_item."""

from __future__ import annotations

import unittest

from modules.m17_laundry.garment_item import GarmentItem


class GarmentItemTests(unittest.TestCase):
    def test_create(self) -> None:
        item = GarmentItem(None, "lo1", "shirt", "wash", weight="0.5")
        self.assertEqual(item.service_type, "wash")
        self.assertEqual(item.weight, 0.5)

    def test_invalid_service_raises(self) -> None:
        with self.assertRaises(ValueError):
            GarmentItem(None, "lo1", "shirt", "nope")


if __name__ == "__main__":
    unittest.main()
