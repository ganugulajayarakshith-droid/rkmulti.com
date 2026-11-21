"""Tests for M23 Payroll — deduction."""

from __future__ import annotations

import unittest

from modules.m23_payroll.deduction import Deduction


class DeductionTests(unittest.TestCase):
    def test_create(self) -> None:
        deduction = Deduction(None, "e1", "500", reason="PF")
        self.assertEqual(deduction.amount, 500)

    def test_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            Deduction(None, "e1", "-1")


if __name__ == "__main__":
    unittest.main()
