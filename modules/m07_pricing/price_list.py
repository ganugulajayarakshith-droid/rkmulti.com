"""M07 Pricing Engine — price_list.

Purpose
-------
Authoritative price list with effective dates, resolving a product's
unit price at a given point in time.

Boundary
--------
* Pricing data + resolution. Money uses Decimal.

Code → tests/modules/m07_pricing/test_price_list.py · 🔒 locked (M07).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal
from typing import Any, Dict, Optional, Union

DateLike = Union[dt.date, str]


def _coerce_date(value: Optional[DateLike]) -> Optional[dt.date]:
    if value is None:
        return None
    if isinstance(value, dt.date):
        return value
    return dt.date.fromisoformat(value)


class PriceEntry:
    def __init__(self, price: object, effective_from: Optional[DateLike] = None, effective_to: Optional[DateLike] = None) -> None:
        self.price = Decimal(str(price))
        self.effective_from = _coerce_date(effective_from)
        self.effective_to = _coerce_date(effective_to)

    def applies_on(self, on: Optional[DateLike] = None) -> bool:
        today = _coerce_date(on) or dt.date.today()
        if self.effective_from and today < self.effective_from:
            return False
        if self.effective_to and today > self.effective_to:
            return False
        return True


class PriceList:
    def __init__(self, list_id: str, name: str, *, currency: str = "INR") -> None:
        if not list_id.strip():
            raise ValueError("PLIST-0001: list_id cannot be empty")
        if not name.strip():
            raise ValueError("PLIST-0002: name cannot be empty")
        self.list_id = list_id.strip()
        self.name = name.strip()
        self.currency = currency.strip().upper()
        self._entries: Dict[str, PriceEntry] = {}

    def set_price(self, product_id: str, price: object, *, effective_from: Optional[DateLike] = None, effective_to: Optional[DateLike] = None) -> None:
        value = Decimal(str(price))
        if value < 0:
            raise ValueError("PLIST-0003: price cannot be negative")
        self._entries[product_id] = PriceEntry(value, effective_from, effective_to)

    def get_price(self, product_id: str, on: Optional[DateLike] = None) -> Optional[Decimal]:
        entry = self._entries.get(product_id)
        if entry is None or not entry.applies_on(on):
            return None
        return entry.price

    def remove(self, product_id: str) -> bool:
        return self._entries.pop(product_id, None) is not None

    def entries(self) -> Dict[str, Decimal]:
        return {k: e.price for k, e in self._entries.items()}

    def __len__(self) -> int:
        return len(self._entries)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "list_id": self.list_id,
            "name": self.name,
            "currency": self.currency,
            "prices": {k: str(v.price) for k, v in self._entries.items()},
        }
