"""M44 Reconciliation — stock_physical_match.

Purpose
-------
Compares system stock against a physical count and reports discrepancies.

Boundary
--------
* Stock↔physical matching only.

Code → tests/modules/m44_reconciliation/test_stock_physical_match.py · 🔒 locked (M44).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List

_ZERO = Decimal("0")


class StockPhysicalMatch:
    """System stock vs physical count."""

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"SPM-0001: invalid decimal {value!r}") from exc

    def match(self, system_stock: Dict[str, object], physical_stock: Dict[str, object]) -> Dict[str, Any]:
        system = {k: self._dec(v) for k, v in system_stock.items()}
        physical = {k: self._dec(v) for k, v in physical_stock.items()}
        discrepancies: List[Dict[str, Any]] = []
        for product in sorted(set(system) | set(physical)):
            sys_qty = system.get(product, _ZERO)
            phys_qty = physical.get(product, _ZERO)
            if sys_qty != phys_qty:
                discrepancies.append(
                    {
                        "product": product,
                        "system_quantity": str(sys_qty),
                        "physical_quantity": str(phys_qty),
                        "variance": str(phys_qty - sys_qty),
                    }
                )
        return {"discrepancies": discrepancies, "is_balanced": len(discrepancies) == 0}
