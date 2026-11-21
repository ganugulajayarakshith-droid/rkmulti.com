"""Tests for M25 Workflow — workflow_engine."""

from __future__ import annotations

import unittest

from modules.m25_workflow.laundry_workflow import laundry_workflow
from modules.m25_workflow.workflow_engine import WorkflowEngine


class WorkflowEngineTests(unittest.TestCase):
    def test_start_and_advance(self) -> None:
        engine = WorkflowEngine()
        engine.register_definition(laundry_workflow())
        instance = engine.start("laundry")
        self.assertEqual(instance.current_step().name, "Pickup")
        engine.advance(instance)
        self.assertEqual(instance.current_step().name, "Received")

    def test_unknown_definition_raises(self) -> None:
        engine = WorkflowEngine()
        with self.assertRaises(ValueError):
            engine.start("nope")


if __name__ == "__main__":
    unittest.main()
