"""Tests for M18 Quality — hygiene_checklist."""

from __future__ import annotations

import unittest

from modules.m18_quality.hygiene_checklist import HygieneChecklist


class HygieneChecklistTests(unittest.TestCase):
    def test_complete(self) -> None:
        checklist = HygieneChecklist("hc1", items=["Clean floor", "Sanitize tanks"])
        self.assertFalse(checklist.is_complete())
        checklist.check_item("Clean floor")
        checklist.check_item("Sanitize tanks")
        self.assertTrue(checklist.is_complete())

    def test_check_unknown_returns_false(self) -> None:
        checklist = HygieneChecklist("hc1", items=["a"])
        self.assertFalse(checklist.check_item("nope"))


if __name__ == "__main__":
    unittest.main()
