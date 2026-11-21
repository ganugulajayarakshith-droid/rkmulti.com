"""Tests for M39 Customer Credit — customer_advance."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m39_customer_credit.customer_advance import CustomerAdvance


class CustomerAdvanceTests(unittest.TestCase):
    def test_record_and_apply(self) -> None:
        advance = CustomerAdvance("c1")
        advance.record_advance("1000")
        advance.apply("400")
        self.assertEqual(advance.balance, Decimal("600"))
        self.assertEqual(len(advance), 2)

    def test_insufficient_raises(self) -> None:
        advance = CustomerAdvance("c1")
        with self.assertRaises(ValueError):
            advance.apply("100")

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            CustomerAdvance("")
        with self.assertRaises(ValueError):
            CustomerAdvance("c1").record_advance("0")


if __name__ == "__main__":
    unittest.main()
