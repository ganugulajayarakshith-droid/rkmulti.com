"""Tests for M36 Recommendation — bundle."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m36_recommendation.bundle import Bundle, BundleCatalog


class BundleTests(unittest.TestCase):
    def test_discounted_price(self) -> None:
        bundle = Bundle("veg combo", ["tomato", "onion", "potato"], price="100", discount_percent="10")
        self.assertTrue(bundle.contains("tomato"))
        self.assertEqual(bundle.discounted_price(), Decimal("90.00"))

    def test_no_discount(self) -> None:
        bundle = Bundle("plain", ["a", "b"], price="50")
        self.assertEqual(bundle.discounted_price(), Decimal("50"))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            Bundle("", ["a"])
        with self.assertRaises(ValueError):
            Bundle("x", [])
        with self.assertRaises(ValueError):
            Bundle("x", ["a"], discount_percent="101")


class BundleCatalogTests(unittest.TestCase):
    def test_add_and_get(self) -> None:
        catalog = BundleCatalog([Bundle("combo", ["a", "b"])])
        self.assertEqual(catalog.get("combo").items, ["a", "b"])
        self.assertEqual(len(catalog), 1)
        self.assertIsNone(catalog.get("missing"))


if __name__ == "__main__":
    unittest.main()
