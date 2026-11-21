"""Tests for M35 Offers — offer."""

from __future__ import annotations

import datetime as dt
import unittest
from decimal import Decimal

from modules.m35_offers.offer import Offer


class OfferTests(unittest.TestCase):
    def test_percentage_discount(self) -> None:
        offer = Offer("10% off", "percentage", "10")
        self.assertEqual(offer.discount_for("250"), Decimal("25.00"))

    def test_flat_discount_capped(self) -> None:
        offer = Offer("flat 50", "flat", "50")
        self.assertEqual(offer.discount_for("30"), Decimal("30.00"))
        self.assertEqual(offer.discount_for("100"), Decimal("50.00"))

    def test_applies_to(self) -> None:
        offer = Offer("veg only", "percentage", "10", business_line="veg", min_quantity="2")
        self.assertTrue(offer.applies_to(business_line="veg", quantity="3"))
        self.assertFalse(offer.applies_to(business_line="fruits", quantity="3"))
        self.assertFalse(offer.applies_to(business_line="veg", quantity="1"))

    def test_validity_window(self) -> None:
        offer = Offer("seasonal", "flat", "10", valid_from=dt.date(2024, 1, 1), valid_to=dt.date(2024, 1, 31))
        self.assertTrue(offer.applies_to(on=dt.date(2024, 1, 15)))
        self.assertFalse(offer.applies_to(on=dt.date(2024, 2, 1)))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            Offer("", "flat", "10")
        with self.assertRaises(ValueError):
            Offer("x", "bogus", "10")
        with self.assertRaises(ValueError):
            Offer("x", "flat", "-1")


if __name__ == "__main__":
    unittest.main()
