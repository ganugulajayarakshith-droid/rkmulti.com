"""Tests for M22 Worker — employee."""

from __future__ import annotations

import unittest

from modules.m22_worker.employee import Employee


class EmployeeTests(unittest.TestCase):
    def test_create(self) -> None:
        employee = Employee("e1", "Ravi", role="cashier")
        self.assertEqual(employee.role, "cashier")
        self.assertTrue(employee.is_active)

    def test_invalid_role_raises(self) -> None:
        with self.assertRaises(ValueError):
            Employee("e1", "Ravi", role="nope")


if __name__ == "__main__":
    unittest.main()
