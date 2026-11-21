"""Tests for M62 Territory & Service Areas — service_area."""

from __future__ import annotations

import unittest

from modules.m62_territory.service_area import ServiceArea


class ServiceAreaTests(unittest.TestCase):
    def test_create_and_contains(self) -> None:
        area = ServiceArea("A1", "Hyderabad West", pincodes=["500001"], cities=["Hyderabad"])
        self.assertTrue(area.contains_pincode("500001"))
        self.assertTrue(area.contains_city("hyderabad"))

    def test_invalid_pincode_raises(self) -> None:
        with self.assertRaises(ValueError):
            ServiceArea("A1", "Hyderabad West", pincodes=["123"])

    def test_empty_city_raises(self) -> None:
        area = ServiceArea("A1", "Hyderabad West")
        with self.assertRaises(ValueError):
            area.add_city("  ")

    def test_remove_pincode(self) -> None:
        area = ServiceArea("A1", "Hyderabad West", pincodes=["500001", "500032"])
        self.assertTrue(area.remove_pincode("500032"))
        self.assertFalse(area.remove_pincode("500032"))

    def test_empty_id_raises(self) -> None:
        with self.assertRaises(ValueError):
            ServiceArea("  ", "Hyderabad West")


if __name__ == "__main__":
    unittest.main()
