"""Tests for M60 Inter-Branch Inventory — transfer_pricing."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m60_inter_branch.transfer_pricing import TransferPricing


class TransferPricingTests(unittest.TestCase):
    def test_transfer_price_no_markup(self) -> None:
        pricing = TransferPricing()
        self.assertEqual(pricing.transfer_price("100"), Decimal("100.00"))

    def test_transfer_price_with_markup(self) -> None:
        pricing = TransferPricing(markup_percent="10")
        self.assertEqual(pricing.transfer_price("100"), Decimal("110.00"))

    def test_line_value(self) -> None:
        pricing = TransferPricing()
        self.assertEqual(pricing.line_value("5", "20"), Decimal("100.00"))

    def test_transfer_value(self) -> None:
        pricing = TransferPricing(markup_percent="10")
        self.assertEqual(pricing.transfer_value("5", "20"), Decimal("110.00"))

    def test_negative_markup_raises(self) -> None:
        with self.assertRaises(ValueError):
            TransferPricing(markup_percent="-1")

    def test_negative_cost_raises(self) -> None:
        pricing = TransferPricing()
        with self.assertRaises(ValueError):
            pricing.transfer_price("-1")


if __name__ == "__main__":
    unittest.main()
