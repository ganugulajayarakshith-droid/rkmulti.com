"""Tests for M39 Customer Credit — credit_limit."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m39_customer_credit.credit_limit import CreditLimit


class CreditLimitTests(unittest.TestCase):
    def test_available_and_usage(self) -> None:
        limit = CreditLimit("c1", "1000")
        self.assertEqual(limit.available(), Decimal("1000"))
        limit.increase_used("300")
        self.assertEqual(limit.used, Decimal("300"))
        self.assertEqual(limit.available(), Decimal("700"))
        self.assertTrue(limit.can_allow("700"))
        self.assertFalse(limit.can_allow("701"))

    def test_exceed_raises(self) -> None:
        limit = CreditLimit("c1", "100")
        with self.assertRaises(ValueError):
            limit.increase_used("200")

    def test_set_limit_below_used_raises(self) -> None:
        limit = CreditLimit("c1", "100")
        limit.increase_used("50")
        with self.assertRaises(ValueError):
            limit.set_limit("40")

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            CreditLimit("", "10")
        with self.assertRaises(ValueError):
            CreditLimit("c1", "-1")


if __name__ == "__main__":
    unittest.main()
