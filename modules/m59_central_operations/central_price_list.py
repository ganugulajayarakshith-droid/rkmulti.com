"""M59 Central Operations — central_price_list.

Purpose
-------
A central master price list broadcast to branches, with optional per-branch
overrides. Reuses M07 PriceList for master and override storage.

Boundary
--------
* Pricing data + resolution. Money uses Decimal.

Code → tests/modules/m59_central_operations/test_central_price_list.py · 🔒 locked (M59).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, List, Optional

from modules.m07_pricing.price_list import PriceList


class CentralPriceList:
    def __init__(self, list_id: str, name: str, *, currency: str = "INR") -> None:
        self._master = PriceList(list_id, name, currency=currency)
        self._overrides: Dict[str, PriceList] = {}

    def set_master_price(self, product_id: str, price: object, **kwargs: Any) -> None:
        self._master.set_price(product_id, price, **kwargs)

    def master_price(self, product_id: str) -> Optional[Decimal]:
        return self._master.get_price(product_id)

    def set_branch_price(self, branch_code: str, product_id: str, price: object, **kwargs: Any) -> None:
        if not branch_code.strip():
            raise ValueError("CPL-0001: branch_code cannot be empty")
        override = self._overrides.get(branch_code.strip())
        if override is None:
            override = PriceList(
                f"{self._master.list_id}:{branch_code.strip()}",
                branch_code.strip(),
                currency=self._master.currency,
            )
            self._overrides[branch_code.strip()] = override
        override.set_price(product_id, price, **kwargs)

    def branch_price(self, branch_code: str, product_id: str) -> Optional[Decimal]:
        override = self._overrides.get(branch_code.strip())
        if override is None:
            return None
        return override.get_price(product_id)

    def effective_price(self, branch_code: str, product_id: str) -> Optional[Decimal]:
        override_price = self.branch_price(branch_code, product_id)
        if override_price is not None:
            return override_price
        return self.master_price(product_id)

    def branches_with_overrides(self) -> List[str]:
        return sorted(self._overrides)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "list_id": self._master.list_id,
            "name": self._master.name,
            "currency": self._master.currency,
            "master": self._master.to_dict(),
            "overrides": {branch: plist.to_dict() for branch, plist in self._overrides.items()},
        }
