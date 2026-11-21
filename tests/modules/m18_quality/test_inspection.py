"""Tests for M18 Quality — inspection."""

from __future__ import annotations

import unittest

from modules.m18_quality.inspection import Inspection


class InspectionTests(unittest.TestCase):
    def test_passed(self) -> None:
        self.assertTrue(Inspection("i1", "Plant A").passed)
        self.assertFalse(Inspection("i1", "Plant A", result="fail").passed)

    def test_invalid_result_raises(self) -> None:
        with self.assertRaises(ValueError):
            Inspection("i1", "Plant A", result="nope")


if __name__ == "__main__":
    unittest.main()
