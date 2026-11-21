"""Tests for M52 Support — insurance_policy."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m52_support.insurance_policy import InsurancePolicy


class InsurancePolicyTests(unittest.TestCase):
    def test_active(self) -> None:
        policy = InsurancePolicy("shop", "500", "100000", dt.date(2024, 1, 1), dt.date(2025, 1, 1))
        self.assertTrue(policy.is_active(dt.date(2024, 6, 1)))
        self.assertFalse(policy.is_active(dt.date(2025, 2, 1)))

    def test_end_before_start_raises(self) -> None:
        with self.assertRaises(ValueError):
            InsurancePolicy("shop", "500", "100000", dt.date(2025, 1, 1), dt.date(2024, 1, 1))


if __name__ == "__main__":
    unittest.main()
