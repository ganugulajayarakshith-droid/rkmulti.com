"""Tests for M25 Workflow — water_filling_workflow."""

from __future__ import annotations

import unittest

from modules.m25_workflow.water_filling_workflow import water_filling_workflow


class WaterFillingWorkflowTests(unittest.TestCase):
    def test_step_count(self) -> None:
        self.assertEqual(water_filling_workflow().step_count, 8)


if __name__ == "__main__":
    unittest.main()
