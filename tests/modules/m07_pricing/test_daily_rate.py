"""Tests for M07 Pricing Engine — daily_rate."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m07_pricing.daily_rate import DailyRateBoard


class DailyRateBoardTests(unittest.TestCase):
    def setUp(self) -> None:
        self.board = DailyRateBoard()
        self.board.set_rate("tomato", "2026-10-01", "40")
        self.board.set_rate("tomato", "2026-10-02", "42")
        self.board.set_rate("potato", "2026-10-01", "30")

    def test_get_rate(self) -> None:
        self.assertEqual(self.board.get_rate("tomato", "2026-10-01"), Decimal("40"))

    def test_latest_rate(self) -> None:
        self.assertEqual(self.board.latest_rate("tomato", "2026-10-03"), Decimal("42"))
        self.assertEqual(self.board.latest_rate("tomato", "2026-10-01"), Decimal("40"))

    def test_latest_rate_none_when_after(self) -> None:
        self.assertIsNone(self.board.latest_rate("potato", "2026-09-30"))

    def test_negative_rate_raises(self) -> None:
        with self.assertRaises(ValueError):
            self.board.set_rate("x", "2026-10-01", "-1")


if __name__ == "__main__":
    unittest.main()
