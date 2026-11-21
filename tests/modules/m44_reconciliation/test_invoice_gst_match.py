"""Tests for M44 Reconciliation — invoice_gst_match."""

from __future__ import annotations

import unittest

from modules.m44_reconciliation.invoice_gst_match import InvoiceGstMatch


class InvoiceGstMatchTests(unittest.TestCase):
    def test_match(self) -> None:
        invoices = [{"invoice_no": "INV1", "taxable_value": "1000", "gst_amount": "180"}]
        gst_data = {"taxable_value": "1000", "gst_amount": "180"}
        result = InvoiceGstMatch().match(invoices, gst_data)
        self.assertTrue(result["is_reconciled"])

    def test_mismatch(self) -> None:
        invoices = [{"invoice_no": "INV1", "taxable_value": "1000", "gst_amount": "180"}]
        gst_data = {"taxable_value": "1000", "gst_amount": "160"}
        result = InvoiceGstMatch().match(invoices, gst_data)
        self.assertFalse(result["is_reconciled"])
        self.assertFalse(result["gst_match"])


if __name__ == "__main__":
    unittest.main()
