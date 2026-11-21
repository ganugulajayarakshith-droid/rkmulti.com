"""Tests for M13 Billing — billing_engine."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m13_billing.bill import Bill
from modules.m13_billing.billing_engine import BillingEngine
from modules.m13_billing.invoice_item import InvoiceItem


class BillingEngineTests(unittest.TestCase):
    def test_compute(self) -> None:
        bill = Bill()
        bill.add_item(InvoiceItem("p1", "Tomato", "2", "50"))
        summary = BillingEngine().compute(bill, discount_percent="10")
        self.assertEqual(summary.subtotal, Decimal("100.00"))
        self.assertEqual(summary.discount, Decimal("10.00"))
        self.assertEqual(summary.taxable, Decimal("90.00"))
        self.assertEqual(summary.grand_total, Decimal("106.20"))


if __name__ == "__main__":
    unittest.main()
