"""M38 Accounting — cash_flow_statement.

Purpose
-------
Cash flow across operating, investing, and financing activities.

Boundary
--------
* Cash flow totals only.

Code → tests/modules/m38_accounting/test_cash_flow_statement.py · 🔒 locked (M38).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict


class CashFlowStatement:
    """Net cash flow from three activity classes."""

    def __init__(
        self,
        *,
        operating: object = "0",
        investing: object = "0",
        financing: object = "0",
    ) -> None:
        self.operating = self._dec(operating)
        self.investing = self._dec(investing)
        self.financing = self._dec(financing)

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"CF-0001: invalid decimal {value!r}") from exc

    @property
    def net_cash_flow(self) -> Decimal:
        return self.operating + self.investing + self.financing

    def to_dict(self) -> Dict[str, Any]:
        return {
            "operating": str(self.operating),
            "investing": str(self.investing),
            "financing": str(self.financing),
            "net_cash_flow": str(self.net_cash_flow),
        }
