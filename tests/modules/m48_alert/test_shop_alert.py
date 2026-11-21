"""Tests for M48 Alert — shop_alert."""

from __future__ import annotations

import unittest

from modules.m48_alert.shop_alert import ShopAlert


class ShopAlertTests(unittest.TestCase):
    def test_lifecycle(self) -> None:
        alert = ShopAlert("s1", "Stock low")
        alert.mark_sent()
        alert.acknowledge()
        self.assertEqual(alert.status, "acknowledged")

    def test_empty_shop_raises(self) -> None:
        with self.assertRaises(ValueError):
            ShopAlert(" ", "Stock low")


if __name__ == "__main__":
    unittest.main()
