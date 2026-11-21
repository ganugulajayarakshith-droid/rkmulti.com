"""Tests for M43 Approval — approval_audit."""

from __future__ import annotations

import unittest

from modules.m43_rules_approval.approval_audit import ApprovalAudit


class ApprovalAuditTests(unittest.TestCase):
    def test_record_and_filter(self) -> None:
        audit = ApprovalAudit()
        audit.record("req-1", "approved", approver_id="owner", note="ok")
        audit.record("req-2", "rejected", approver_id="manager")
        self.assertEqual(len(audit), 2)
        self.assertEqual(len(audit.entries("req-1")), 1)

    def test_invalid_raises(self) -> None:
        audit = ApprovalAudit()
        with self.assertRaises(ValueError):
            audit.record("", "approved")
        with self.assertRaises(ValueError):
            audit.record("req-1", "bogus")


if __name__ == "__main__":
    unittest.main()
