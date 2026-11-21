"""M13 Billing — invoice_item.

Purpose
-------
An invoice line item with amount and tax amount.

Boundary
--------
* Data + amount. Money uses Decimal.

Code → tests/modules/m13_billing/test_invoice_item.py · 🔒 locked (M13).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict


class InvoiceItem:
    def __init__(self, product_id: str, description: str, quantity: object, rate: object, *, tax_rate: object = Decimal("0")) -> None:
        if not product_id.strip():
            raise ValueError("II-0001: product_id cannot be empty")
        qty = Decimal(str(quantity))
        price = Decimal(str(rate))
        rate_pct = Decimal(str(tax_rate))
        if qty < 0 or price < 0:
            raise ValueError("II-0002: quantity and rate must be >= 0")
        self.product_id = product_id.strip()
        self.description = description
        self.quantity = qty
        self.rate = price
        self.tax_rate = rate_pct
        self.amount = (qty * price).quantize(Decimal("0.01"))
        self.tax_amount = (self.amount * rate_pct / Decimal("100")).quantize(Decimal("0.01"))

    @property
    def total(self) -> Decimal:
        return self.amount + self.tax_amount

    def to_dict(self) -> Dict[str, Any]:
        return {
            "product_id": self.product_id,
            "description": self.description,
            "quantity": str(self.quantity),
            "rate": str(self.rate),
            "amount": str(self.amount),
            "tax_amount": str(self.tax_amount),
        }
