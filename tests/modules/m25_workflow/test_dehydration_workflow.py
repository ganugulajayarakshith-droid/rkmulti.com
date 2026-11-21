"""Tests for M25 Workflow — dehydration_workflow."""

from __future__ import annotations

import unittest

from modules.m25_workflow.dehydration_workflow import dehydration_workflow


class DehydrationWorkflowTests(unittest.TestCase):
    def test_step_count(self) -> None:
        self.assertEqual(dehydration_workflow().step_count, 7)


if __name__ == "__main__":
    unittest.main()
