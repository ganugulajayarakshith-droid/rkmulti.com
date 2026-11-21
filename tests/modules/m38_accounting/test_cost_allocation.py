"""Tests for M38 Accounting — cost_allocation."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m38_accounting.cost_allocation import CostAllocation


class CostAllocationTests(unittest.TestCase):
    def test_equal_default_weights(self) -> None:
        allocation = CostAllocation()
        shares = allocation.allocate("700")
        self.assertEqual(sum(shares.values()), Decimal("700.00"))
        self.assertEqual(shares["veg"], Decimal("100.00"))

    def test_weighted_allocation(self) -> None:
        allocation = CostAllocation({"veg": "3", "kirana": "1"})
        shares = allocation.allocate("900")  # total weight = 3 + 1 + 5 defaults = 9
        self.assertEqual(shares["veg"], Decimal("300.00"))
        self.assertEqual(shares["kirana"], Decimal("100.00"))
        self.assertEqual(sum(shares.values()), Decimal("900.00"))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            CostAllocation({"veg": "-1"})
        with self.assertRaises(ValueError):
            CostAllocation().allocate("-1")


if __name__ == "__main__":
    unittest.main()
