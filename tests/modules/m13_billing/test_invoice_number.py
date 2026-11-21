"""Tests for M13 Billing — invoice_number."""

from __future__ import annotations

import unittest

from modules.m13_billing.invoice_number import generate_invoice_number, validate_invoice_number


class InvoiceNumberTests(unittest.TestCase):
    def test_generate(self) -> None:
        self.assertEqual(generate_invoice_number("inv", 42), "INV-000042")

    def test_validate(self) -> None:
        self.assertTrue(validate_invoice_number("INV-000042"))
        self.assertFalse(validate_invoice_number("nope"))

    def test_invalid_inputs_raise(self) -> None:
        with self.assertRaises(ValueError):
            generate_invoice_number("", 1)
        with self.assertRaises(ValueError):
            generate_invoice_number("inv", -1)


if __name__ == "__main__":
    unittest.main()
