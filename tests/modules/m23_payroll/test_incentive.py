"""Tests for M23 Payroll — incentive."""

from __future__ import annotations

import unittest

from modules.m23_payroll.incentive import Incentive


class IncentiveTests(unittest.TestCase):
    def test_create(self) -> None:
        incentive = Incentive(None, "e1", "1000", reason="target met")
        self.assertEqual(incentive.amount, 1000)


if __name__ == "__main__":
    unittest.main()
