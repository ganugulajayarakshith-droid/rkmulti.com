"""Tests for M47 Equipment — equipment_issue."""

from __future__ import annotations

import unittest

from modules.m47_equipment.equipment_issue import EquipmentIssue


class EquipmentIssueTests(unittest.TestCase):
    def test_resolve(self) -> None:
        issue = EquipmentIssue("e1", "motor failure", severity="critical")
        self.assertEqual(issue.status, "open")
        issue.resolve()
        self.assertEqual(issue.status, "resolved")

    def test_invalid_severity_raises(self) -> None:
        with self.assertRaises(ValueError):
            EquipmentIssue("e1", "broken", severity="extreme")

    def test_empty_description_raises(self) -> None:
        with self.assertRaises(ValueError):
            EquipmentIssue("e1", " ")


if __name__ == "__main__":
    unittest.main()
