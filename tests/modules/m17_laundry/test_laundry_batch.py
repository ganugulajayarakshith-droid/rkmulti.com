"""Tests for M17 Laundry — laundry_batch."""

from __future__ import annotations

import unittest

from modules.m17_laundry.laundry_batch import LaundryBatch


class LaundryBatchTests(unittest.TestCase):
    def test_status(self) -> None:
        batch = LaundryBatch("b1")
        batch.set_status("washing")
        self.assertEqual(batch.status, "washing")

    def test_invalid_status_raises(self) -> None:
        with self.assertRaises(ValueError):
            LaundryBatch("b1", status="nope")


if __name__ == "__main__":
    unittest.main()
