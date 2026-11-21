"""M38 Accounting — balance_sheet.

Purpose
-------
A simple balance sheet: total assets must equal liabilities plus equity.

Boundary
--------
* Balance sheet totals only.

Code → tests/modules/m38_accounting/test_balance_sheet.py · 🔒 locked (M38).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict


class BalanceSheet:
    """Assets = liabilities + equity."""

    def __init__(
        self,
        *,
        assets: object = "0",
        liabilities: object = "0",
        equity: object = "0",
    ) -> None:
        self.assets = self._dec(assets)
        self.liabilities = self._dec(liabilities)
        self.equity = self._dec(equity)

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"BS-0001: invalid decimal {value!r}") from exc

    @property
    def total_assets(self) -> Decimal:
        return self.assets

    @property
    def total_liabilities(self) -> Decimal:
        return self.liabilities

    @property
    def total_equity(self) -> Decimal:
        return self.equity

    @property
    def liabilities_plus_equity(self) -> Decimal:
        return self.liabilities + self.equity

    @property
    def is_balanced(self) -> bool:
        return self.assets == self.liabilities_plus_equity

    def to_dict(self) -> Dict[str, Any]:
        return {
            "assets": str(self.assets),
            "liabilities": str(self.liabilities),
            "equity": str(self.equity),
            "liabilities_plus_equity": str(self.liabilities_plus_equity),
            "is_balanced": self.is_balanced,
        }
