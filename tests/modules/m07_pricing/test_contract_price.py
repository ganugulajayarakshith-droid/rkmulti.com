"""Tests for M07 Pricing Engine — contract_price."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m07_pricing.contract_price import ContractPrice


class ContractPriceTests(unittest.TestCase):
    def test_create(self) -> None:
        contract = ContractPrice("ct1", "c1", "p1", "35", min_quantity="10")
        self.assertEqual(contract.price, Decimal("35"))

    def test_applies_quantity_threshold(self) -> None:
        contract = ContractPrice("ct1", "c1", "p1", "35", min_quantity="10")
        self.assertTrue(contract.applies("10"))
        self.assertFalse(contract.applies("9"))

    def test_negative_price_raises(self) -> None:
        with self.assertRaises(ValueError):
            ContractPrice("ct1", "c1", "p1", "-1")


if __name__ == "__main__":
    unittest.main()
