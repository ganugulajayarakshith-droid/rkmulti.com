"""M05 Product Catalog — product_price_list.

Purpose
-------
Named price list mapping products to reference prices. Price resolution
logic lives in M07.

Boundary
--------
* Data/reference only. Money uses Decimal.

Code → tests/modules/m05_catalog/test_product_price_list.py · 🔒 locked (M05).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Iterable, List, Optional, Tuple


class ProductPriceList:
    def __init__(self, list_id: str, name: str, *, currency: str = "INR") -> None:
        if not list_id.strip():
            raise ValueError("PL-0001: list_id cannot be empty")
        if not name.strip():
            raise ValueError("PL-0002: name cannot be empty")
        self.list_id = list_id.strip()
        self.name = name.strip()
        self.currency = currency.strip().upper()
        self._prices: Dict[str, Decimal] = {}

    def set_price(self, product_id: str, price: object) -> None:
        value = Decimal(str(price))
        if value < 0:
            raise ValueError("PL-0003: price cannot be negative")
        self._prices[product_id] = value

    def set_many(self, entries: Iterable[Tuple[str, object]]) -> None:
        for product_id, price in entries:
            self.set_price(product_id, price)

    def get_price(self, product_id: str) -> Optional[Decimal]:
        return self._prices.get(product_id)

    def remove(self, product_id: str) -> bool:
        return self._prices.pop(product_id, None) is not None

    def entries(self) -> Dict[str, Decimal]:
        return dict(self._prices)

    def __len__(self) -> int:
        return len(self._prices)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "list_id": self.list_id,
            "name": self.name,
            "currency": self.currency,
            "prices": {k: str(v) for k, v in self._prices.items()},
        }
