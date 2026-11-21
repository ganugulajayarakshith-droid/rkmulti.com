"""Tests for M39 Customer Credit — credit_account."""

from __future__ import annotations

import unittest

from modules.m39_customer_credit.credit_account import CreditAccount


class CreditAccountTests(unittest.TestCase):
    def test_lifecycle(self) -> None:
        account = CreditAccount("c1")
        self.assertTrue(account.is_active())
        account.suspend()
        self.assertFalse(account.is_active())
        account.activate()
        self.assertTrue(account.is_active())
        account.close()
        self.assertEqual(account.status, "closed")

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            CreditAccount("")
        with self.assertRaises(ValueError):
            CreditAccount("c1", status="bogus")


if __name__ == "__main__":
    unittest.main()
