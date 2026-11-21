"""Tests for M64 Franchise Governance — compliance_check."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m64_franchise_governance.compliance_check import ComplianceCheck


class ComplianceCheckTests(unittest.TestCase):
    def test_record_and_compliance(self) -> None:
        check = ComplianceCheck()
        check.record("C1", True)
        check.record("C2", True)
        self.assertTrue(check.is_compliant())
        self.assertEqual(check.pass_rate(), Decimal("1.00"))

    def test_failure(self) -> None:
        check = ComplianceCheck()
        check.record("C1", True)
        check.record("C2", False, "missing document")
        self.assertFalse(check.is_compliant())
        self.assertEqual(check.failed_count(), 1)

    def test_empty_not_compliant(self) -> None:
        check = ComplianceCheck()
        self.assertFalse(check.is_compliant())
        self.assertEqual(check.pass_rate(), Decimal("0"))

    def test_empty_control_id_raises(self) -> None:
        check = ComplianceCheck()
        with self.assertRaises(ValueError):
            check.record("  ", True)


if __name__ == "__main__":
    unittest.main()
