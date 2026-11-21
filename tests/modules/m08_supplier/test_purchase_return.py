"""Tests for M08 Supplier / Procurement — purchase_return."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m08_supplier.purchase_item import PurchaseItem
from modules.m08_supplier.purchase_return import PurchaseReturn


class PurchaseReturnTests(unittest.TestCase):
    def test_total(self) -> None:
        ret = PurchaseReturn("r1", "pu1", "s1", reason="damaged", items=[
            PurchaseItem("p1", "2", "15"),
        ])
        self.assertEqual(ret.total, Decimal("30.00"))

    def test_invalid_ids_raise(self) -> None:
        with self.assertRaises(ValueError):
            PurchaseReturn("", "pu1", "s1")


if __name__ == "__main__":
    unittest.main()
