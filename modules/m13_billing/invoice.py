"""M13 Billing — invoice.

Purpose
-------
A formal invoice tied to a bill and invoice number, with paid status.

Boundary
--------
* Data + totals. Money uses Decimal.

Code → tests/modules/m13_billing/test_invoice.py · 🔒 locked (M13).
"""

from __future__ import annotations

from decimal import Decimal
from typing import List, Optional

from modules.m13_billing.invoice_item import InvoiceItem

_VALID_STATUS = {"unpaid", "paid", "partial", "void"}


class Invoice:
    def __init__(
        self,
        invoice_id: str,
        invoice_number: str,
        bill_id: str,
        customer_id: str,
        *,
        items: Optional[List[InvoiceItem]] = None,
        status: str = "unpaid",
    ) -> None:
        if not invoice_id.strip():
            raise ValueError("INV-0001: invoice_id cannot be empty")
        if not invoice_number.strip():
            raise ValueError("INV-0002: invoice_number cannot be empty")
        if status not in _VALID_STATUS:
            raise ValueError(f"INV-0003: invalid status {status!r}")
        self.invoice_id = invoice_id.strip()
        self.invoice_number = invoice_number.strip()
        self.bill_id = bill_id
        self.customer_id = customer_id
        self.status = status
        self.items: List[InvoiceItem] = []
        for item in items or []:
            self.add_item(item)

    def add_item(self, item: InvoiceItem) -> None:
        self.items.append(item)

    def total(self) -> Decimal:
        return sum((i.total for i in self.items), Decimal("0")).quantize(Decimal("0.01"))

    def mark_paid(self) -> None:
        self.status = "paid"

    @property
    def is_paid(self) -> bool:
        return self.status == "paid"

    def to_dict(self) -> dict:
        return {
            "invoice_id": self.invoice_id,
            "invoice_number": self.invoice_number,
            "status": self.status,
            "total": str(self.total()),
        }
