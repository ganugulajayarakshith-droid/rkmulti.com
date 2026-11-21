"""Tests for M44 Reconciliation — stock_physical_match."""

from __future__ import annotations

import unittest

from modules.m44_reconciliation.stock_physical_match import StockPhysicalMatch


class StockPhysicalMatchTests(unittest.TestCase):
    def test_match(self) -> None:
        result = StockPhysicalMatch().match(
            {"rice": "10", "water": "5"},
            {"rice": "9", "water": "5"},
        )
        self.assertFalse(result["is_balanced"])
        self.assertEqual(len(result["discrepancies"]), 1)
        self.assertEqual(result["discrepancies"][0]["variance"], "-1")

    def test_balanced(self) -> None:
        result = StockPhysicalMatch().match({"rice": "10"}, {"rice": "10"})
        self.assertTrue(result["is_balanced"])


if __name__ == "__main__":
    unittest.main()
