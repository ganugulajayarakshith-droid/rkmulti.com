"""Tests for M43 Approval — approval_workflow."""

from __future__ import annotations

import unittest

from modules.m43_rules_approval.approval_workflow import ApprovalWorkflow


class ApprovalWorkflowTests(unittest.TestCase):
    def _workflow(self) -> ApprovalWorkflow:
        return ApprovalWorkflow([("1000", "manager"), ("5000", "owner")])

    def test_requires_approval(self) -> None:
        workflow = self._workflow()
        self.assertFalse(workflow.requires_approval("500"))
        self.assertTrue(workflow.requires_approval("1000"))
        self.assertTrue(workflow.requires_approval("6000"))

    def test_approvers_for(self) -> None:
        workflow = self._workflow()
        self.assertEqual(workflow.approvers_for("6000"), ["manager", "owner"])
        self.assertEqual(workflow.approvers_for("2000"), ["manager"])

    def test_invalid_raises(self) -> None:
        workflow = ApprovalWorkflow()
        with self.assertRaises(ValueError):
            workflow.add_step("-1", "manager")
        with self.assertRaises(ValueError):
            workflow.add_step("100", "")


if __name__ == "__main__":
    unittest.main()
