"""Tests for M15 Production — label_data."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m15_production.label_data import LabelData


class LabelDataTests(unittest.TestCase):
    def test_create(self) -> None:
        label = LabelData("b1", "p1", produced_date="2026-01-01", net_weight="0.5", barcode="8901234567890")
        self.assertEqual(label.net_weight, Decimal("0.5"))
        self.assertEqual(label.barcode, "8901234567890")


if __name__ == "__main__":
    unittest.main()
