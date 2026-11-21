"""Tests for M21 Delivery Intelligence — delivery_batching."""

from __future__ import annotations

import unittest

from modules.m21_delivery_intelligence.delivery_batching import DeliveryBatching


class DeliveryBatchingTests(unittest.TestCase):
    def test_batch(self) -> None:
        batching = DeliveryBatching()
        batching.add("d1", "north")
        batching.add("d2", "north")
        batching.add("d3", "south")
        self.assertEqual(batching.batch_for("north"), ["d1", "d2"])
        self.assertEqual(batching.total_deliveries(), 3)


if __name__ == "__main__":
    unittest.main()
