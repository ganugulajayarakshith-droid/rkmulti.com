"""Tests for M38 Accounting — budget."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m38_accounting.budget import Budget


class BudgetTests(unittest.TestCase):
    def test_variance(self) -> None:
        budget = Budget("July")
        budget.set_budget("rent", "10000")
        budget.set_actual("rent", "9000")
        self.assertEqual(budget.variance("rent"), Decimal("1000"))

    def test_keys_and_totals(self) -> None:
        budget = Budget("July")
        budget.set_budget("rent", "10000")
        budget.set_budget("salaries", "50000")
        self.assertEqual(budget.keys(), ["rent", "salaries"])
        self.assertEqual(budget.budgeted("rent"), Decimal("10000"))
        self.assertEqual(budget.actual("rent"), Decimal("0"))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            Budget("")
        with self.assertRaises(ValueError):
            Budget("x").set_budget("rent", "-1")


if __name__ == "__main__":
    unittest.main()
