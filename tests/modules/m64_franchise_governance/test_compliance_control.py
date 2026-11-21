"""Tests for M64 Franchise Governance — compliance_control."""

from __future__ import annotations

import unittest

from modules.m64_franchise_governance.compliance_control import ComplianceControl


class ComplianceControlTests(unittest.TestCase):
    def test_create(self) -> None:
        control = ComplianceControl("C1", "P1", "Submit GST returns", severity="critical", frequency="monthly")
        self.assertEqual(control.severity, "critical")

    def test_invalid_severity_raises(self) -> None:
        with self.assertRaises(ValueError):
            ComplianceControl("C1", "P1", "Desc", severity="mystery")

    def test_invalid_frequency_raises(self) -> None:
        with self.assertRaises(ValueError):
            ComplianceControl("C1", "P1", "Desc", frequency="mystery")

    def test_empty_description_raises(self) -> None:
        with self.assertRaises(ValueError):
            ComplianceControl("C1", "P1", "  ")


if __name__ == "__main__":
    unittest.main()
