"""Tests for M23 Payroll — advance."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m23_payroll.advance import Advance


class AdvanceTests(unittest.TestCase):
    def test_adjust_and_settle(self) -> None:
        advance = Advance(None, "e1", "5000")
        advance.adjust("5000")
        self.assertEqual(advance.outstanding, Decimal("0"))
        self.assertEqual(advance.status, "settled")

    def test_over_adjust_raises(self) -> None:
        advance = Advance(None, "e1", "1000")
        with self.assertRaises(ValueError):
            advance.adjust("2000")


if __name__ == "__main__":
    unittest.main()
