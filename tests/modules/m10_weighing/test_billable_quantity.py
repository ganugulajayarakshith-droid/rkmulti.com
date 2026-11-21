"""Tests for M10 Weighing — billable_quantity."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m10_weighing.billable_quantity import billable_quantity, is_variable_quantity


class BillableQuantityTests(unittest.TestCase):
    def test_actual_preferred(self) -> None:
        self.assertEqual(billable_quantity("2.0", "2.2"), Decimal("2.200"))

    def test_ordered_when_no_actual(self) -> None:
        self.assertEqual(billable_quantity("2.0", None), Decimal("2.000"))

    def test_is_variable(self) -> None:
        self.assertTrue(is_variable_quantity("2.0", "2.2"))
        self.assertFalse(is_variable_quantity("2.0", "2.0"))

    def test_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            billable_quantity("-1", None)


if __name__ == "__main__":
    unittest.main()
