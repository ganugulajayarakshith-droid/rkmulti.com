"""Tests for M13 Billing — invoice."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m13_billing.invoice import Invoice
from modules.m13_billing.invoice_item import InvoiceItem


class InvoiceTests(unittest.TestCase):
    def test_total_and_pay(self) -> None:
        invoice = Invoice("i1", "INV-000001", "b1", "c1", items=[InvoiceItem("p1", "x", "2", "50")])
        self.assertEqual(invoice.total(), Decimal("100.00"))
        invoice.mark_paid()
        self.assertTrue(invoice.is_paid)

    def test_invalid_status_raises(self) -> None:
        with self.assertRaises(ValueError):
            Invoice("i1", "INV-000001", "b1", "c1", status="nope")


if __name__ == "__main__":
    unittest.main()
