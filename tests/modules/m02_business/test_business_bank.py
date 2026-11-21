"""Tests for M02 Business Management — business_bank."""

from __future__ import annotations

import unittest

from modules.m02_business.business_bank import BusinessBank


class BusinessBankTests(unittest.TestCase):
    def test_create(self) -> None:
        bank = BusinessBank("HDFC Bank", ifsc="HDFC0001234", account_number="1234567890")
        self.assertEqual(bank.ifsc, "HDFC0001234")

    def test_masked_account(self) -> None:
        bank = BusinessBank("HDFC", account_number="1234567890")
        self.assertEqual(bank.masked_account, "XXXXXX7890")

    def test_invalid_ifsc_raises(self) -> None:
        with self.assertRaises(ValueError):
            BusinessBank("HDFC", ifsc="BAD")

    def test_invalid_upi_raises(self) -> None:
        with self.assertRaises(ValueError):
            BusinessBank("HDFC", upi_id="no-at-sign")

    def test_invalid_account_type_raises(self) -> None:
        with self.assertRaises(ValueError):
            BusinessBank("HDFC", account_type="nope")

    def test_to_dict_masks_account(self) -> None:
        data = BusinessBank("HDFC", account_number="1234567890").to_dict()
        self.assertEqual(data["account_number"], "XXXXXX7890")


if __name__ == "__main__":
    unittest.main()
