"""Tests for M23 Payroll — salary_payment."""

from __future__ import annotations

import unittest

from modules.m23_payroll.salary_payment import SalaryPayment


class SalaryPaymentTests(unittest.TestCase):
    def test_create(self) -> None:
        payment = SalaryPayment(None, "e1", "15000", period_id="p1")
        self.assertEqual(payment.amount, 15000)

    def test_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            SalaryPayment(None, "e1", "-1")


if __name__ == "__main__":
    unittest.main()
