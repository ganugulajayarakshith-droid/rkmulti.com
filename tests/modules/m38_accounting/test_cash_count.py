"""Tests for M38 Accounting — cash_count."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m38_accounting.cash_count import CashCount


class CashCountTests(unittest.TestCase):
    def test_variance(self) -> None:
        self.assertEqual(CashCount("100", "90").variance, Decimal("-10"))
        self.assertTrue(CashCount("100", "100").is_balanced)

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            CashCount("abc", "10")


if __name__ == "__main__":
    unittest.main()
