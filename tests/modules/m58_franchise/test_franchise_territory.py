"""Tests for M58 Franchise Management — franchise_territory."""

from __future__ import annotations

import unittest

from modules.m58_franchise.franchise_territory import FranchiseTerritory


class FranchiseTerritoryTests(unittest.TestCase):
    def test_create_and_contains(self) -> None:
        territory = FranchiseTerritory("T1", "Hyderabad West", pincodes=["500001"], cities=["Hyderabad"])
        self.assertTrue(territory.contains_pincode("500001"))
        self.assertTrue(territory.contains_city("hyderabad"))

    def test_invalid_pincode_raises(self) -> None:
        with self.assertRaises(ValueError):
            FranchiseTerritory("T1", "Hyderabad West", pincodes=["123"])

    def test_overlap_by_pincode(self) -> None:
        t1 = FranchiseTerritory("T1", "West", pincodes=["500001"])
        t2 = FranchiseTerritory("T2", "Central", pincodes=["500001"])
        self.assertTrue(t1.overlaps(t2))

    def test_no_overlap(self) -> None:
        t1 = FranchiseTerritory("T1", "West", pincodes=["500001"])
        t2 = FranchiseTerritory("T2", "East", pincodes=["500032"])
        self.assertFalse(t1.overlaps(t2))

    def test_overlap_by_city(self) -> None:
        t1 = FranchiseTerritory("T1", "West", cities=["Hyderabad"])
        t2 = FranchiseTerritory("T2", "Central", cities=["hyderabad"])
        self.assertTrue(t1.overlaps(t2))


if __name__ == "__main__":
    unittest.main()
