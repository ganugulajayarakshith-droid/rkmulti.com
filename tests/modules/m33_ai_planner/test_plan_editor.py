"""Tests for M33 AI Planner — plan_editor."""

from __future__ import annotations

import datetime as dt
import unittest
from decimal import Decimal

from modules.m33_ai_planner.plan_builder import PlanBuilder, PlanItem
from modules.m33_ai_planner.plan_editor import PlanEditor


class PlanEditorTests(unittest.TestCase):
    def _plan(self):
        return PlanBuilder().build("c1", "monthly", [
            {"item": "rice", "business_line": "kirana", "quantity": "5", "unit": "kg", "scheduled_on": dt.date(2024, 2, 1)},
        ])

    def test_edit_draft(self) -> None:
        editor = PlanEditor()
        plan = self._plan()
        editor.add_item(plan, PlanItem("water", "ro_water", "2", "can", dt.date(2024, 2, 2)))
        editor.update_quantity(plan, 0, "6")
        editor.reschedule(plan, 0, dt.date(2024, 2, 3))
        self.assertEqual(plan.items[0].quantity, Decimal("6"))
        self.assertEqual(plan.items[0].scheduled_on, dt.date(2024, 2, 3))
        self.assertEqual(len(plan), 2)

    def test_confirm_and_cancel(self) -> None:
        editor = PlanEditor()
        plan = self._plan()
        editor.confirm(plan)
        self.assertEqual(plan.status, "confirmed")
        self.assertIsNotNone(plan.confirmed_at)

        other = self._plan()
        editor.cancel(other)
        self.assertEqual(other.status, "cancelled")

    def test_edit_after_confirm_raises(self) -> None:
        editor = PlanEditor()
        plan = self._plan()
        editor.confirm(plan)
        with self.assertRaises(ValueError):
            editor.update_quantity(plan, 0, "7")
        with self.assertRaises(ValueError):
            editor.confirm(plan)


if __name__ == "__main__":
    unittest.main()
