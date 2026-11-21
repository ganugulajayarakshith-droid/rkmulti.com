"""Tests for M39 Customer Credit — credit_risk."""

from __future__ import annotations

import unittest

from modules.m39_customer_credit.credit_risk import CreditRisk, CreditRiskAssessor


class CreditRiskAssessorTests(unittest.TestCase):
    def test_low_risk(self) -> None:
        risk = CreditRiskAssessor().assess("c1")
        self.assertEqual(risk.band, "low")
        self.assertEqual(risk.score, 100)

    def test_high_risk(self) -> None:
        risk = CreditRiskAssessor().assess("c1", overdue_count=5, days_past_due=30, payment_on_time_rate="0.5")
        self.assertEqual(risk.band, "high")


class CreditRiskTests(unittest.TestCase):
    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            CreditRisk("", 50, "low")
        with self.assertRaises(ValueError):
            CreditRisk("c1", 101, "low")
        with self.assertRaises(ValueError):
            CreditRisk("c1", 50, "bogus")


if __name__ == "__main__":
    unittest.main()
