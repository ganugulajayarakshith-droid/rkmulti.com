"""Tests for M15 Production — yield_tracking."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m15_production.yield_tracking import YieldTracking


class YieldTrackingTests(unittest.TestCase):
    def test_yield_percent(self) -> None:
        tracking = YieldTracking()
        rec = tracking.record("b1", "10", "8")
        self.assertEqual(rec.yield_percent, Decimal("80"))

    def test_yield_for(self) -> None:
        tracking = YieldTracking()
        tracking.record("b1", "10", "8")
        self.assertEqual(tracking.yield_for("b1").output_quantity, Decimal("8"))
        self.assertIsNone(tracking.yield_for("nope"))


if __name__ == "__main__":
    unittest.main()
