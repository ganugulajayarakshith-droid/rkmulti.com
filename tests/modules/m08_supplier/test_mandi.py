"""Tests for M08 Supplier / Procurement — mandi."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m08_supplier.mandi import Mandi


class MandiTests(unittest.TestCase):
    def test_create(self) -> None:
        mandi = Mandi("m1", "Rythu Bazaar", location="Hyderabad", commission_rate="5")
        self.assertEqual(mandi.commission_rate, Decimal("5"))

    def test_negative_rate_raises(self) -> None:
        with self.assertRaises(ValueError):
            Mandi("m1", "X", commission_rate="-1")

    def test_empty_name_raises(self) -> None:
        with self.assertRaises(ValueError):
            Mandi("m1", "  ")


if __name__ == "__main__":
    unittest.main()
