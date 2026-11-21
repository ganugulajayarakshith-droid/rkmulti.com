"""Tests for M12 Order Management — order_status."""

from __future__ import annotations

import unittest

from modules.m12_order.order_status import OrderStatus, can_transition, next_statuses


class OrderStatusTests(unittest.TestCase):
    def test_can_transition(self) -> None:
        self.assertTrue(can_transition("draft", "confirmed"))
        self.assertFalse(can_transition("draft", "delivered"))
        self.assertTrue(can_transition("ready", "out_for_delivery"))

    def test_next_statuses(self) -> None:
        self.assertIn("processing", next_statuses("confirmed"))

    def test_parse_raises(self) -> None:
        with self.assertRaises(ValueError):
            OrderStatus.parse("nope")


if __name__ == "__main__":
    unittest.main()
