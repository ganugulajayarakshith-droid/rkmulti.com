"""Tests for M22 Worker — shift."""

from __future__ import annotations

import unittest

from modules.m22_worker.shift import Shift


class ShiftTests(unittest.TestCase):
    def test_create(self) -> None:
        shift = Shift("s1", "Morning", start_time="06:00", end_time="14:00")
        self.assertEqual(shift.start_time, "06:00")

    def test_empty_name_raises(self) -> None:
        with self.assertRaises(ValueError):
            Shift("s1", "  ")


if __name__ == "__main__":
    unittest.main()
