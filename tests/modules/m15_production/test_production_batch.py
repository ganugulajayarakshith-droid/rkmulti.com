"""Tests for M15 Production — production_batch."""

from __future__ import annotations

import unittest

from modules.m15_production.production_batch import ProductionBatch


class ProductionBatchTests(unittest.TestCase):
    def test_create(self) -> None:
        batch = ProductionBatch("b1", "po1", input_quantity="50")
        self.assertEqual(batch.input_quantity, 50)
        batch.set_status("completed")
        self.assertEqual(batch.status, "completed")

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            ProductionBatch("b1", "po1", input_quantity="0")


if __name__ == "__main__":
    unittest.main()
