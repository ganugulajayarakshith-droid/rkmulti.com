"""Tests for M33 AI Planner — plan_estimator."""

from __future__ import annotations

import datetime as dt
import unittest
from decimal import Decimal

from modules.m33_ai_planner.plan_builder import PlanBuilder
from modules.m33_ai_planner.plan_estimator import PlanEstimator


class PlanEstimatorTests(unittest.TestCase):
    def test_estimate(self) -> None:
        plan = PlanBuilder().build("c1", "monthly", [
            {"item": "rice", "business_line": "kirana", "quantity": "5", "unit": "kg", "scheduled_on": dt.date(2024, 2, 1)},
            {"item": "water", "business_line": "ro_water", "quantity": "2", "unit": "can", "scheduled_on": dt.date(2024, 2, 1)},
        ])
        estimator = PlanEstimator({"rice": "60", "water": "20"})
        estimate = estimator.estimate(plan)
        self.assertEqual(estimate.total, Decimal("340.00"))
        self.assertEqual(len(estimate.line_items), 2)

    def test_missing_price_is_zero(self) -> None:
        plan = PlanBuilder().build("c1", "x", [
            {"item": "unknown", "quantity": "3", "scheduled_on": dt.date(2024, 2, 1)},
        ])
        self.assertEqual(PlanEstimator().estimate(plan).total, Decimal("0.00"))

    def test_invalid_price_raises(self) -> None:
        estimator = PlanEstimator()
        with self.assertRaises(ValueError):
            estimator.set_price("rice", "-1")
        with self.assertRaises(ValueError):
            estimator.set_price("", "10")


if __name__ == "__main__":
    unittest.main()
