"""Tests for M18 Quality — test_result."""

from __future__ import annotations

import unittest

from modules.m18_quality.test_result import TestResult as QualityTestResult

# The domain class is named ``TestResult``; keep pytest from collecting it as a
# test class (it has a constructor and no ``test_*`` methods).
QualityTestResult.__test__ = False


class TestResultTests(unittest.TestCase):
    def test_passed(self) -> None:
        result = QualityTestResult("t1", "b1", "tds", "50", minimum="10", maximum="100")
        self.assertTrue(result.passed)

    def test_out_of_range(self) -> None:
        result = QualityTestResult("t1", "b1", "tds", "150", maximum="100")
        self.assertFalse(result.passed)

    def test_no_limits_passes(self) -> None:
        self.assertTrue(QualityTestResult("t1", "b1", "ph", "7").passed)


if __name__ == "__main__":
    unittest.main()
