"""Tests for M47 Equipment — warranty."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m47_equipment.warranty import Warranty


class WarrantyTests(unittest.TestCase):
    def test_active(self) -> None:
        warranty = Warranty("e1", dt.date(2024, 1, 1), 12)
        self.assertTrue(warranty.is_active(dt.date(2024, 6, 1)))
        self.assertFalse(warranty.is_active(dt.date(2025, 2, 1)))

    def test_days_remaining(self) -> None:
        warranty = Warranty("e1", dt.date(2024, 1, 1), 12)
        self.assertEqual(warranty.days_remaining(dt.date(2024, 12, 1)), 31)

    def test_zero_months_raises(self) -> None:
        with self.assertRaises(ValueError):
            Warranty("e1", dt.date(2024, 1, 1), 0)


if __name__ == "__main__":
    unittest.main()
