"""Tests for M25 Workflow — workflow_step."""

from __future__ import annotations

import unittest

from modules.m25_workflow.workflow_step import WorkflowStep


class WorkflowStepTests(unittest.TestCase):
    def test_create(self) -> None:
        step = WorkflowStep("s1", "Wash")
        self.assertEqual(step.name, "Wash")

    def test_empty_raises(self) -> None:
        with self.assertRaises(ValueError):
            WorkflowStep("", "x")
        with self.assertRaises(ValueError):
            WorkflowStep("s1", "  ")


if __name__ == "__main__":
    unittest.main()
