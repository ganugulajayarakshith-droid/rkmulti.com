"""Tests for M08 Supplier / Procurement — supplier."""

from __future__ import annotations

import unittest

from modules.m08_supplier.supplier import Supplier


class SupplierTests(unittest.TestCase):
    def test_create(self) -> None:
        supplier = Supplier("s1", "Mandi Traders", business_line="veg", credit_days=7)
        self.assertEqual(supplier.business_line, "veg")
        self.assertTrue(supplier.is_active)

    def test_invalid_inputs_raise(self) -> None:
        with self.assertRaises(ValueError):
            Supplier("", "X")
        with self.assertRaises(ValueError):
            Supplier("s1", "X", credit_days=-1)
        with self.assertRaises(ValueError):
            Supplier("s1", "X", status="nope")

    def test_to_dict(self) -> None:
        data = Supplier("s1", "X", business_line="kirana").to_dict()
        self.assertEqual(data["business_line"], "kirana")


if __name__ == "__main__":
    unittest.main()
