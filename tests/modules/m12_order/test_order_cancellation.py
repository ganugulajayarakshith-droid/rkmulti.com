"""Tests for M12 Order Management — order_cancellation."""

from __future__ import annotations

import unittest

from modules.m12_order.order import Order
from modules.m12_order.order_cancellation import OrderCancellation


class OrderCancellationTests(unittest.TestCase):
    def test_cancel(self) -> None:
        order = Order(None, "c1", status="confirmed")
        cancellation = OrderCancellation()
        cancellation.cancel(order, "changed mind")
        self.assertEqual(order.status, "cancelled")
        self.assertTrue(cancellation.is_cancelled(order))


if __name__ == "__main__":
    unittest.main()
