"""Tests for M33 AI Planner — plan_executor."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m33_ai_planner.plan_builder import PlanBuilder
from modules.m33_ai_planner.plan_editor import PlanEditor
from modules.m33_ai_planner.plan_executor import PlanExecutor


class PlanExecutorTests(unittest.TestCase):
    def test_execute_confirmed_plan(self) -> None:
        plan = PlanBuilder().build("c1", "monthly", [
            {"item": "rice", "business_line": "kirana", "quantity": "5", "unit": "kg", "scheduled_on": dt.date(2024, 2, 1)},
        ])
        PlanEditor().confirm(plan)
        executor = PlanExecutor()
        execution = executor.execute(plan)
        self.assertEqual(plan.status, "completed")
        self.assertEqual(execution.plan_id, plan.plan_id)
        self.assertEqual(len(execution.executed_items), 1)
        self.assertEqual(len(executor.executions(plan.plan_id)), 1)

    def test_execute_unconfirmed_raises(self) -> None:
        plan = PlanBuilder().build("c1", "monthly", [])
        with self.assertRaises(ValueError):
            PlanExecutor().execute(plan)


if __name__ == "__main__":
    unittest.main()
