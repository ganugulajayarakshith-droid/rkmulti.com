"""Tests for M08 Supplier / Procurement — supplier_credit."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m08_supplier.supplier_credit import SupplierCredit


class SupplierCreditTests(unittest.TestCase):
    def test_outstanding(self) -> None:
        credit = SupplierCredit("s1")
        credit.add_credit("1000")
        credit.add_payment("300")
        self.assertEqual(credit.outstanding(), Decimal("700"))

    def test_opening_balance(self) -> None:
        credit = SupplierCredit("s1", opening_balance="500")
        credit.add_credit("100")
        self.assertEqual(credit.outstanding(), Decimal("600"))

    def test_negative_amount_raises(self) -> None:
        credit = SupplierCredit("s1")
        with self.assertRaises(ValueError):
            credit.add_credit("-1")


if __name__ == "__main__":
    unittest.main()
