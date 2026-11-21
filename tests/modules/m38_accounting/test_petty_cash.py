"""Tests for M38 Accounting — petty_cash."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m38_accounting.petty_cash import PettyCash


class PettyCashTests(unittest.TestCase):
    def test_replenish_and_spend(self) -> None:
        petty = PettyCash("100")
        petty.replenish("50")
        petty.spend("30", "tea")
        self.assertEqual(petty.balance, Decimal("120"))
        self.assertEqual(len(petty), 2)

    def test_insufficient_raises(self) -> None:
        petty = PettyCash("10")
        with self.assertRaises(ValueError):
            petty.spend("20", "tea")

    def test_negative_opening_raises(self) -> None:
        with self.assertRaises(ValueError):
            PettyCash("-1")


if __name__ == "__main__":
    unittest.main()
