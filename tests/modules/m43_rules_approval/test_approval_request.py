"""Tests for M43 Approval — approval_request."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m43_rules_approval.approval_request import ApprovalRequest


class ApprovalRequestTests(unittest.TestCase):
    def test_approve(self) -> None:
        request = ApprovalRequest("purchase order", "5000", requester_id="u1")
        request.approve("owner", "ok")
        self.assertEqual(request.status, "approved")
        self.assertEqual(request.approver_id, "owner")

    def test_reject(self) -> None:
        request = ApprovalRequest("discount", "100")
        request.reject("manager")
        self.assertEqual(request.status, "rejected")

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            ApprovalRequest("", "10")
        with self.assertRaises(ValueError):
            ApprovalRequest("x", "-1")


if __name__ == "__main__":
    unittest.main()
