"""Tests for M08 Supplier / Procurement — supplier_advance."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m08_supplier.supplier_advance import SupplierAdvance


class SupplierAdvanceTests(unittest.TestCase):
    def test_outstanding(self) -> None:
        advance = SupplierAdvance("a1", "s1", "1000")
        self.assertEqual(advance.outstanding, Decimal("1000"))

    def test_adjust(self) -> None:
        advance = SupplierAdvance("a1", "s1", "1000")
        self.assertEqual(advance.adjust("400"), Decimal("600"))

    def test_adjust_settles(self) -> None:
        advance = SupplierAdvance("a1", "s1", "1000")
        advance.adjust("1000")
        self.assertEqual(advance.status, "settled")

    def test_over_adjust_raises(self) -> None:
        advance = SupplierAdvance("a1", "s1", "100")
        with self.assertRaises(ValueError):
            advance.adjust("200")


if __name__ == "__main__":
    unittest.main()
