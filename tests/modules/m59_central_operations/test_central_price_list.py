"""Tests for M59 Central Operations — central_price_list."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m59_central_operations.central_price_list import CentralPriceList


class CentralPriceListTests(unittest.TestCase):
    def test_master_price(self) -> None:
        prices = CentralPriceList("PL1", "Central")
        prices.set_master_price("p1", "100")
        self.assertEqual(prices.master_price("p1"), Decimal("100"))

    def test_branch_override(self) -> None:
        prices = CentralPriceList("PL1", "Central")
        prices.set_master_price("p1", "100")
        prices.set_branch_price("B001", "p1", "90")
        self.assertEqual(prices.effective_price("B001", "p1"), Decimal("90"))
        self.assertEqual(prices.effective_price("B002", "p1"), Decimal("100"))

    def test_branches_with_overrides(self) -> None:
        prices = CentralPriceList("PL1", "Central")
        prices.set_branch_price("B001", "p1", "90")
        prices.set_branch_price("B002", "p1", "95")
        self.assertEqual(prices.branches_with_overrides(), ["B001", "B002"])

    def test_empty_branch_raises(self) -> None:
        prices = CentralPriceList("PL1", "Central")
        with self.assertRaises(ValueError):
            prices.set_branch_price("  ", "p1", "90")


if __name__ == "__main__":
    unittest.main()
