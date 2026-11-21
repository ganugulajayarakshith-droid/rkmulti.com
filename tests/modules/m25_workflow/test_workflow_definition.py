"""Tests for M25 Workflow — workflow_definition."""

from __future__ import annotations

import unittest

from modules.m25_workflow.workflow_definition import WorkflowDefinition
from modules.m25_workflow.workflow_step import WorkflowStep


class WorkflowDefinitionTests(unittest.TestCase):
    def test_steps(self) -> None:
        definition = WorkflowDefinition("d1", "W", steps=[WorkflowStep("s1", "A"), WorkflowStep("s2", "B")])
        self.assertEqual(definition.step_count, 2)
        self.assertEqual(definition.step_at(0).name, "A")
        self.assertIsNone(definition.step_at(5))


if __name__ == "__main__":
    unittest.main()
