"""Tests for M09 Inventory — stock_alert."""

from __future__ import annotations

import unittest

from modules.m09_inventory.stock_alert import StockAlert


class StockAlertTests(unittest.TestCase):
    def test_check(self) -> None:
        alert = StockAlert()
        alert.set_threshold("p1", low="10", critical="5")
        self.assertEqual(alert.check("p1", "20"), "ok")
        self.assertEqual(alert.check("p1", "10"), "low")
        self.assertEqual(alert.check("p1", "5"), "critical")

    def test_check_no_threshold(self) -> None:
        alert = StockAlert()
        self.assertEqual(alert.check("nope", "0"), "ok")

    def test_check_all(self) -> None:
        alert = StockAlert()
        alert.set_threshold("p1", low="10")
        results = alert.check_all({"p1": "5", "p2": "100"})
        self.assertEqual(results, [("p1", "low")])

    def test_invalid_threshold_raises(self) -> None:
        alert = StockAlert()
        with self.assertRaises(ValueError):
            alert.set_threshold("p1", low="10", critical="20")


if __name__ == "__main__":
    unittest.main()
