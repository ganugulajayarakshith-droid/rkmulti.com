"""Tests for M03 Identity & Access — staff_account."""

from __future__ import annotations

import unittest

from modules.m03_identity.staff_account import StaffAccount


class StaffAccountTests(unittest.TestCase):
    def test_create(self) -> None:
        account = StaffAccount("sa1", "u1", business_line="veg", role="cashier")
        self.assertEqual(account.business_line, "veg")
        self.assertTrue(account.is_active)

    def test_invalid_inputs_raise(self) -> None:
        with self.assertRaises(ValueError):
            StaffAccount("", "u1")
        with self.assertRaises(ValueError):
            StaffAccount("sa1", "  ")

    def test_to_dict(self) -> None:
        data = StaffAccount("sa1", "u1", branch_code="B001").to_dict()
        self.assertEqual(data["branch_code"], "B001")


if __name__ == "__main__":
    unittest.main()
