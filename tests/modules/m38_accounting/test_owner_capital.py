"""Tests for M38 Accounting — owner_capital."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m38_accounting.owner_capital import OwnerCapital


class OwnerCapitalTests(unittest.TestCase):
    def test_contributions(self) -> None:
        capital = OwnerCapital("owner-1")
        capital.contribute("100000")
        capital.contribute("50000")
        self.assertEqual(capital.total, Decimal("150000"))
        self.assertEqual(len(capital), 2)

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            OwnerCapital().contribute("0")


if __name__ == "__main__":
    unittest.main()
