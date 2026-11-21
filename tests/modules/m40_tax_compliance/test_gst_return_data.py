"""Tests for M40 Tax — gst_return_data."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m40_tax_compliance.gst_return_data import GstReturnData


class GstReturnDataTests(unittest.TestCase):
    def test_net_tax_and_balance(self) -> None:
        data = GstReturnData(
            "2024-01", outward_supplies="10000", output_tax="1800",
            input_tax_credit="1200", tax_paid="600",
        )
        self.assertEqual(data.net_tax, Decimal("600"))
        self.assertEqual(data.balance_due, Decimal("0"))

    def test_mark_filed(self) -> None:
        data = GstReturnData("2024-01")
        data.mark_filed()
        self.assertEqual(data.status, "filed")

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            GstReturnData("")
        with self.assertRaises(ValueError):
            GstReturnData("2024-01", status="bogus")


if __name__ == "__main__":
    unittest.main()
