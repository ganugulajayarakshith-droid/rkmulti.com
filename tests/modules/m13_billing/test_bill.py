"""Tests for M13 Billing — bill."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m13_billing.bill import Bill
from modules.m13_billing.invoice_item import InvoiceItem


class BillTests(unittest.TestCase):
    def test_subtotal_and_grand_total(self) -> None:
        bill = Bill()
        bill.add_item(InvoiceItem("p1", "Tomato", "2", "50"))
        bill.add_item(InvoiceItem("p2", "Potato", "3", "10"))
        bill.discount = Decimal("10")
        bill.tax = Decimal("5")
        self.assertEqual(bill.subtotal(), Decimal("130.00"))
        self.assertEqual(bill.grand_total(), Decimal("125.00"))


if __name__ == "__main__":
    unittest.main()
