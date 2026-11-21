"""M40 Tax — gst_return_data.

Purpose
-------
GST return figures for a filing period (GSTR-1/3B style): outward supplies,
output tax, input tax credit, tax paid, and filing status.

Boundary
--------
* Return data + net tax math only.

Code → tests/modules/m40_tax_compliance/test_gst_return_data.py · 🔒 locked (M40).
"""

from __future__ import annotations

import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional

_STATUSES = {"draft", "filed"}


class GstReturnData:
    """GST return figures for one period."""

    def __init__(
        self,
        period: str,
        *,
        outward_supplies: object = "0",
        output_tax: object = "0",
        input_tax_credit: object = "0",
        tax_paid: object = "0",
        status: str = "draft",
        return_id: Optional[str] = None,
    ) -> None:
        if not period.strip():
            raise ValueError("GST-0001: period cannot be empty")
        if status not in _STATUSES:
            raise ValueError(f"GST-0002: invalid status {status!r}")
        self.return_id = return_id or uuid.uuid4().hex
        self.period = period.strip()
        self.outward_supplies = self._dec(outward_supplies)
        self.output_tax = self._dec(output_tax)
        self.input_tax_credit = self._dec(input_tax_credit)
        self.tax_paid = self._dec(tax_paid)
        self.status = status

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"GST-0003: invalid decimal {value!r}") from exc

    @property
    def net_tax(self) -> Decimal:
        return self.output_tax - self.input_tax_credit

    @property
    def balance_due(self) -> Decimal:
        return self.net_tax - self.tax_paid

    def mark_filed(self) -> None:
        self.status = "filed"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "return_id": self.return_id,
            "period": self.period,
            "outward_supplies": str(self.outward_supplies),
            "output_tax": str(self.output_tax),
            "input_tax_credit": str(self.input_tax_credit),
            "net_tax": str(self.net_tax),
            "tax_paid": str(self.tax_paid),
            "balance_due": str(self.balance_due),
            "status": self.status,
        }
