"""M44 Reconciliation — invoice_gst_match.

Purpose
-------
Compares invoice totals against GST return figures and reports matches or
mismatches.

Boundary
--------
* Invoice↔GST matching only.

Code → tests/modules/m44_reconciliation/test_invoice_gst_match.py · 🔒 locked (M44).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List

_ZERO = Decimal("0")


class InvoiceGstMatch:
    """Invoice totals vs GST return."""

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"IGM-0001: invalid decimal {value!r}") from exc

    def match(self, invoices: List[Dict[str, Any]], gst_data: Dict[str, object]) -> Dict[str, Any]:
        taxable_total = sum((self._dec(i["taxable_value"]) for i in invoices), _ZERO)
        gst_total = sum((self._dec(i["gst_amount"]) for i in invoices), _ZERO)
        gst_taxable = self._dec(gst_data["taxable_value"])
        gst_gst = self._dec(gst_data["gst_amount"])
        return {
            "invoice_taxable": str(taxable_total),
            "gst_taxable": str(gst_taxable),
            "invoice_gst": str(gst_total),
            "gst_gst": str(gst_gst),
            "taxable_match": taxable_total == gst_taxable,
            "gst_match": gst_total == gst_gst,
            "is_reconciled": taxable_total == gst_taxable and gst_total == gst_gst,
        }
