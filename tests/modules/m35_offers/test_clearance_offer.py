"""Tests for M35 Offers — clearance_offer."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m35_offers.clearance_offer import ClearanceOffer
from modules.m35_offers.clearance_rule import ClearanceRule


class ClearanceOfferTests(unittest.TestCase):
    def test_discount_for(self) -> None:
        offer = ClearanceOffer("tomato", "veg", "25", reason="near expiry")
        self.assertEqual(offer.discount_for("100"), Decimal("25.00"))

    def test_applies_via_rule(self) -> None:
        rule = ClearanceRule("aged", min_stock_age_days=180)
        offer = ClearanceOffer("tomato", "veg", "25", rule=rule)
        self.assertTrue(offer.applies(stock_age_days=200))
        self.assertFalse(offer.applies(stock_age_days=100))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            ClearanceOffer("", "veg", "25")
        with self.assertRaises(ValueError):
            ClearanceOffer("tomato", "veg", "101")
        with self.assertRaises(ValueError):
            ClearanceOffer("tomato", "unknown", "25")


if __name__ == "__main__":
    unittest.main()
