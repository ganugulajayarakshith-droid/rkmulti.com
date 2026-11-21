"""Tests for M34 Loyalty — loyalty_tier."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m34_loyalty.loyalty_tier import LoyaltyTier, LoyaltyTierCatalog


class LoyaltyTierTests(unittest.TestCase):
    def test_matches(self) -> None:
        tier = LoyaltyTier("gold", 2000, "1.5")
        self.assertTrue(tier.matches(2000))
        self.assertFalse(tier.matches(1999))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            LoyaltyTier("", 0, "1")
        with self.assertRaises(ValueError):
            LoyaltyTier("x", -1, "1")
        with self.assertRaises(ValueError):
            LoyaltyTier("x", 0, "0")


class LoyaltyTierCatalogTests(unittest.TestCase):
    def test_tier_for(self) -> None:
        catalog = LoyaltyTierCatalog()
        self.assertEqual(catalog.tier_for(0).name, "bronze")
        self.assertEqual(catalog.tier_for(500).name, "silver")
        self.assertEqual(catalog.tier_for(2000).name, "gold")
        self.assertEqual(catalog.tier_for(5000).name, "platinum")

    def test_custom_catalog(self) -> None:
        catalog = LoyaltyTierCatalog([LoyaltyTier("base", 0, "1")])
        self.assertEqual(catalog.tier_for(9999).name, "base")
        self.assertEqual(len(catalog), 1)


if __name__ == "__main__":
    unittest.main()
