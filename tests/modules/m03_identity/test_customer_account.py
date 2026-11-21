"""Tests for M03 Identity & Access — customer_account."""

from __future__ import annotations

import unittest

from modules.m03_identity.customer_account import CustomerAccount


class CustomerAccountTests(unittest.TestCase):
    def test_create(self) -> None:
        account = CustomerAccount("ca1", "c1", login_identifier="9876543210")
        self.assertTrue(account.is_active)
        self.assertEqual(account.login_identifier, "9876543210")

    def test_invalid_inputs_raise(self) -> None:
        with self.assertRaises(ValueError):
            CustomerAccount("", "c1")
        with self.assertRaises(ValueError):
            CustomerAccount("ca1", "  ")
        with self.assertRaises(ValueError):
            CustomerAccount("ca1", "c1", status="nope")

    def test_to_dict(self) -> None:
        data = CustomerAccount("ca1", "c1").to_dict()
        self.assertEqual(data["status"], "active")


if __name__ == "__main__":
    unittest.main()
