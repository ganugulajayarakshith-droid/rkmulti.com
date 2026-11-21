"""Tests for M33 AI Planner — plan_builder."""

from __future__ import annotations

import datetime as dt
import unittest
from decimal import Decimal

from modules.m33_ai_planner.plan_builder import PlanBuilder, PlanItem
from modules.m33_ai_planner.plan_template import PlanTemplate


class PlanBuilderTests(unittest.TestCase):
    def test_build_from_dicts(self) -> None:
        builder = PlanBuilder()
        plan = builder.build("c1", "monthly", [
            {"item": "rice", "business_line": "kirana", "quantity": "5", "unit": "kg", "scheduled_on": dt.date(2024, 2, 1)},
        ])
        self.assertEqual(plan.status, "draft")
        self.assertEqual(len(plan), 1)
        self.assertEqual(plan.items[0].business_line, "kirana")
        self.assertEqual(plan.items[0].quantity, Decimal("5"))

    def test_build_from_template(self) -> None:
        template = PlanTemplate("monthly", items=[
            {"item": "rice", "business_line": "kirana", "quantity": "5", "unit": "kg", "offset_days": 0},
            {"item": "water", "business_line": "ro_water", "quantity": "2", "unit": "can", "offset_days": 3},
        ])
        plan = PlanBuilder().build_from_template("c1", "Feb plan", template, on=dt.date(2024, 2, 1))
        self.assertEqual(plan.items[0].scheduled_on, dt.date(2024, 2, 1))
        self.assertEqual(plan.items[1].scheduled_on, dt.date(2024, 2, 4))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            PlanItem("", "veg", "1", "kg", dt.date(2024, 1, 1))
        with self.assertRaises(ValueError):
            PlanItem("rice", "veg", "0", "kg", dt.date(2024, 1, 1))
        with self.assertRaises(ValueError):
            PlanBuilder().build("", "x", [])


if __name__ == "__main__":
    unittest.main()
