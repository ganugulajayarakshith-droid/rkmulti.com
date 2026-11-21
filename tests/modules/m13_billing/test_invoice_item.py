"""Tests for M13 Billing — invoice_item."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m13_billing.invoice_item import InvoiceItem


class InvoiceItemTests(unittest.TestCase):
    def test_amount_and_tax(self) -> None:
        item = InvoiceItem("p1", "Tomato", "2", "50", tax_rate="10")
        self.assertEqual(item.amount, Decimal("100.00"))
        self.assertEqual(item.tax_amount, Decimal("10.00"))
        self.assertEqual(item.total, Decimal("110.00"))


if __name__ == "__main__":
    unittest.main()
