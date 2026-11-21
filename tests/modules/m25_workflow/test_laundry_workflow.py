"""Tests for M25 Workflow — laundry_workflow."""

from __future__ import annotations

import unittest

from modules.m25_workflow.laundry_workflow import laundry_workflow


class LaundryWorkflowTests(unittest.TestCase):
    def test_step_count(self) -> None:
        self.assertEqual(laundry_workflow().step_count, 10)

    def test_first_step(self) -> None:
        self.assertEqual(laundry_workflow().step_at(0).name, "Pickup")


if __name__ == "__main__":
    unittest.main()
