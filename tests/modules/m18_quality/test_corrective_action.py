"""Tests for M18 Quality — corrective_action."""

from __future__ import annotations

import unittest

from modules.m18_quality.corrective_action import CorrectiveAction


class CorrectiveActionTests(unittest.TestCase):
    def test_status(self) -> None:
        action = CorrectiveAction("ca1", "nc1", "Replace filter")
        action.set_status("completed")
        self.assertEqual(action.status, "completed")

    def test_invalid_status_raises(self) -> None:
        with self.assertRaises(ValueError):
            CorrectiveAction("ca1", "nc1", "x", status="nope")


if __name__ == "__main__":
    unittest.main()
