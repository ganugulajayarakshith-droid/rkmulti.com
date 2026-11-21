"""M13 Billing — bill.

Purpose
-------
A bill: line items with subtotal, discount, tax, and grand total.

Boundary
--------
* Data + totals. Money uses Decimal.

Code → tests/modules/m13_billing/test_bill.py · 🔒 locked (M13).
"""

from __future__ import annotations

import uuid
from decimal import Decimal
from typing import List, Optional

from modules.m13_billing.invoice_item import InvoiceItem


class Bill:
    def __init__(self, bill_id: Optional[str] = None, customer_id: Optional[str] = None) -> None:
        self.bill_id = bill_id or uuid.uuid4().hex
        self.customer_id = customer_id
        self.items: List[InvoiceItem] = []
        self.discount = Decimal("0")
        self.tax = Decimal("0")

    def add_item(self, item: InvoiceItem) -> None:
        self.items.append(item)

    def subtotal(self) -> Decimal:
        return sum((i.amount for i in self.items), Decimal("0")).quantize(Decimal("0.01"))

    def grand_total(self) -> Decimal:
        return (self.subtotal() - self.discount + self.tax).quantize(Decimal("0.01"))

    @property
    def item_count(self) -> int:
        return len(self.items)

    def to_dict(self) -> dict:
        return {
            "bill_id": self.bill_id,
            "customer_id": self.customer_id,
            "subtotal": str(self.subtotal()),
            "discount": str(self.discount),
            "tax": str(self.tax),
            "grand_total": str(self.grand_total()),
        }
