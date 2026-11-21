"""M61 Franchise Finance — profit_share.

Purpose
-------
Configurable profit-sharing allocation between the franchisee and Head Office.
The default is the 49:51 split (49% franchisee / 51% Head Office), and the
rule enforces that the two percentages sum to exactly 100.

Boundary
--------
* Allocation math only. Money uses Decimal; no float.

Code → tests/modules/m61_franchise_finance/test_profit_share.py · 🔒 locked (M61).
"""

from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP
from typing import Any, Dict

_HUNDRED = Decimal("100")
_PAISE = Decimal("0.01")
_PARTIES = {"franchisee", "head_office"}


class ProfitShareRule:
    def __init__(self, *, franchisee_percent: object = "49", head_office_percent: object = "51") -> None:
        franchisee = Decimal(str(franchisee_percent))
        head_office = Decimal(str(head_office_percent))
        if franchisee < 0 or franchisee > 100:
            raise ValueError("PSH-0001: franchisee_percent must be between 0 and 100")
        if head_office < 0 or head_office > 100:
            raise ValueError("PSH-0002: head_office_percent must be between 0 and 100")
        if franchisee + head_office != _HUNDRED:
            raise ValueError("PSH-0003: percentages must sum to 100")
        self.franchisee_percent = franchisee
        self.head_office_percent = head_office

    def allocate(self, profit: object) -> Dict[str, Decimal]:
        value = Decimal(str(profit))
        franchisee = (value * self.franchisee_percent / _HUNDRED).quantize(_PAISE, rounding=ROUND_HALF_UP)
        head_office = (value - franchisee).quantize(_PAISE)
        return {"franchisee": franchisee, "head_office": head_office}

    def share_for(self, party: str, profit: object) -> Decimal:
        if party not in _PARTIES:
            raise ValueError(f"PSH-0004: unknown party {party!r}")
        return self.allocate(profit)[party]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "franchisee_percent": str(self.franchisee_percent),
            "head_office_percent": str(self.head_office_percent),
        }
