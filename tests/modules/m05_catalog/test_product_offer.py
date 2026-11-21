"""Tests for M05 Product Catalog — product_offer."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m05_catalog.product_offer import ProductOffer


class ProductOfferTests(unittest.TestCase):
    def test_create(self) -> None:
        offer = ProductOffer("o1", "p1", "percent", "10")
        self.assertEqual(offer.value, Decimal("10"))

    def test_invalid_type_raises(self) -> None:
        with self.assertRaises(ValueError):
            ProductOffer("o1", "p1", "nope", "10")

    def test_to_dict(self) -> None:
        data = ProductOffer("o1", "p1", "flat", "50").to_dict()
        self.assertEqual(data["offer_type"], "flat")


if __name__ == "__main__":
    unittest.main()
