"""Tests for M04 Customer Management — customer_segment."""

from __future__ import annotations

import unittest

from modules.m04_customer.customer_segment import CustomerSegment


class CustomerSegmentTests(unittest.TestCase):
    def test_five_segments(self) -> None:
        self.assertEqual(
            CustomerSegment.all_values(),
            ["household", "hotel", "restaurant", "office", "bulk"],
        )

    def test_from_value(self) -> None:
        self.assertEqual(CustomerSegment.from_value(" HOTEL "), CustomerSegment.HOTEL)
        self.assertIsNone(CustomerSegment.from_value("nope"))

    def test_parse_raises(self) -> None:
        with self.assertRaises(ValueError):
            CustomerSegment.parse("nope")

    def test_label(self) -> None:
        self.assertEqual(CustomerSegment.BULK.label, "Bulk")


if __name__ == "__main__":
    unittest.main()
