"""Tests for M07 Pricing Engine — price_list."""

from __future__ import annotations

import datetime as dt
import unittest
from decimal import Decimal

from modules.m07_pricing.price_list import PriceList


class PriceListTests(unittest.TestCase):
    def test_set_and_get_price(self) -> None:
        plist = PriceList("pl1", "Retail")
        plist.set_price("p1", "40")
        self.assertEqual(plist.get_price("p1"), Decimal("40"))

    def test_effective_dates(self) -> None:
        plist = PriceList("pl1", "Retail")
        plist.set_price("p1", "40", effective_from="2026-01-01", effective_to="2026-12-31")
        self.assertIsNone(plist.get_price("p1", dt.date(2027, 1, 1)))
        self.assertEqual(plist.get_price("p1", dt.date(2026, 6, 1)), Decimal("40"))

    def test_negative_price_raises(self) -> None:
        plist = PriceList("pl1", "Retail")
        with self.assertRaises(ValueError):
            plist.set_price("p1", "-1")

    def test_remove(self) -> None:
        plist = PriceList("pl1", "Retail")
        plist.set_price("p1", "10")
        self.assertTrue(plist.remove("p1"))
        self.assertFalse(plist.remove("p1"))


if __name__ == "__main__":
    unittest.main()
