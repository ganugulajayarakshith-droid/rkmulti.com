"""Tests for M31 Personal Commerce Brain — purchase_pattern."""

from __future__ import annotations

import datetime as dt
import unittest
from decimal import Decimal

from modules.m31_commerce_brain.purchase_pattern import PurchasePattern, PurchasePatternStore


class PurchasePatternTests(unittest.TestCase):
    def test_record_and_averages(self) -> None:
        pattern = PurchasePattern("c1", "rice", business_line="kirana", unit="kg")
        pattern.record_purchase("5", "250", on=dt.date(2024, 1, 1))
        pattern.record_purchase("5", "250", on=dt.date(2024, 1, 29))
        self.assertEqual(pattern.purchase_count, 2)
        self.assertEqual(pattern.average_quantity, Decimal("5.00"))
        self.assertEqual(pattern.average_amount, Decimal("250.00"))
        self.assertEqual(pattern.days_between, 28)

    def test_next_expected_on(self) -> None:
        pattern = PurchasePattern("c1", "rice", quantity="5", last_purchase_on=dt.date(2024, 1, 29))
        self.assertEqual(pattern.next_expected_on(28), dt.date(2024, 2, 26))

    def test_store_records_into_existing_pattern(self) -> None:
        store = PurchasePatternStore()
        store.record("c1", "water", "2", "40", business_line="ro_water", unit="can", on=dt.date(2024, 1, 1))
        store.record("c1", "water", "2", "40", business_line="ro_water", unit="can", on=dt.date(2024, 1, 8))
        pattern = store.get("c1", "water")
        self.assertIsNotNone(pattern)
        self.assertEqual(pattern.purchase_count, 2)
        self.assertEqual(store.for_customer("c1")[0].business_line, "ro_water")

    def test_negative_raises(self) -> None:
        pattern = PurchasePattern("c1", "rice")
        with self.assertRaises(ValueError):
            pattern.record_purchase("-1", "10", on=dt.date(2024, 1, 1))

    def test_invalid_input_raises(self) -> None:
        with self.assertRaises(ValueError):
            PurchasePattern("", "rice")
        with self.assertRaises(ValueError):
            PurchasePattern("c1", "rice", business_line="unknown")


if __name__ == "__main__":
    unittest.main()
