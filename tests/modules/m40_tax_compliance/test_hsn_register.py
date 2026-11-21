"""Tests for M40 Tax — hsn_register."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m40_tax_compliance.hsn_register import HsnEntry, HsnRegister


class HsnRegisterTests(unittest.TestCase):
    def test_rate_lookup(self) -> None:
        register = HsnRegister([HsnEntry("0702", "Tomato", "0"), HsnEntry("1006", "Rice", "5")])
        self.assertEqual(register.rate("1006"), Decimal("5"))
        self.assertEqual(register.rate("missing"), Decimal("0"))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            HsnEntry("", "x", "5")
        with self.assertRaises(ValueError):
            HsnEntry("1006", "Rice", "101")


if __name__ == "__main__":
    unittest.main()
