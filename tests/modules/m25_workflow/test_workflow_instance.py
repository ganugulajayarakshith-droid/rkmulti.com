"""Tests for M25 Workflow — workflow_instance."""

from __future__ import annotations

import unittest

from modules.m25_workflow.workflow_definition import WorkflowDefinition
from modules.m25_workflow.workflow_instance import WorkflowInstance
from modules.m25_workflow.workflow_step import WorkflowStep


class WorkflowInstanceTests(unittest.TestCase):
    def test_advance_to_completion(self) -> None:
        definition = WorkflowDefinition("d1", "W", steps=[WorkflowStep("s1", "A"), WorkflowStep("s2", "B")])
        instance = WorkflowInstance(None, definition)
        self.assertEqual(instance.current_step().name, "A")
        instance.advance()
        self.assertEqual(instance.current_step().name, "B")
        instance.advance()
        self.assertTrue(instance.is_complete())
        self.assertEqual(instance.status, "completed")


if __name__ == "__main__":
    unittest.main()
