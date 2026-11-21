"""Tests for M23 Payroll — payroll_report."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m23_payroll.payroll_report import PayrollReport
from modules.m23_payroll.salary_payment import SalaryPayment


class PayrollReportTests(unittest.TestCase):
    def test_aggregate(self) -> None:
        report = PayrollReport("p1")
        report.add_payment(SalaryPayment(None, "e1", "15000", period_id="p1"))
        report.add_payment(SalaryPayment(None, "e2", "12000", period_id="p1"))
        report.add_payment(SalaryPayment(None, "e1", "500", period_id="p1"))
        self.assertEqual(report.total_paid(), Decimal("27500"))
        self.assertEqual(report.employee_count(), 2)


if __name__ == "__main__":
    unittest.main()
