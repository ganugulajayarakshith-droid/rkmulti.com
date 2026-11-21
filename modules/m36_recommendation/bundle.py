"""M36 Recommendation — bundle.

Purpose
-------
Product bundles (a group of items sold together, optionally at a discount).
The catalog stores bundles and computes discounted bundle prices.

Boundary
--------
* Bundle data + price math only.

Code → tests/modules/m36_recommendation/test_bundle.py · 🔒 locked (M36).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

from modules.m02_business.business_line import BusinessLine


class Bundle:
    """A group of products offered together."""

    def __init__(
        self,
        name: str,
        items: List[str],
        *,
        price: Optional[object] = None,
        discount_percent: Optional[object] = None,
        business_line: Optional[str] = None,
    ) -> None:
        if not name.strip():
            raise ValueError("BD-0001: name cannot be empty")
        if not items or any(not i.strip() for i in items):
            raise ValueError("BD-0002: items must be a non-empty list of names")
        self.name = name.strip()
        self.items = [i.strip() for i in items]
        self.price = self._dec(price) if price is not None else None
        self.discount_percent = self._dec(discount_percent) if discount_percent is not None else None
        if self.price is not None and self.price < 0:
            raise ValueError("BD-0003: price cannot be negative")
        if self.discount_percent is not None and not 0 <= self.discount_percent <= 100:
            raise ValueError("BD-0004: discount_percent must be between 0 and 100")
        self.business_line = BusinessLine.parse(business_line).value if business_line else None

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"BD-0005: invalid decimal {value!r}") from exc

    def contains(self, product: str) -> bool:
        return product in self.items

    def discounted_price(self) -> Optional[Decimal]:
        if self.price is None:
            return None
        if self.discount_percent is None:
            return self.price
        return (self.price * (Decimal("1") - self.discount_percent / Decimal("100"))).quantize(
            Decimal("0.01")
        )

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "items": list(self.items),
            "price": str(self.price) if self.price is not None else None,
            "discount_percent": str(self.discount_percent) if self.discount_percent is not None else None,
            "business_line": self.business_line,
            "discounted_price": str(self.discounted_price()) if self.discounted_price() is not None else None,
        }


class BundleCatalog:
    """A registry of bundles by name."""

    def __init__(self, bundles: Optional[List[Bundle]] = None) -> None:
        self._bundles: Dict[str, Bundle] = {}
        for bundle in bundles or []:
            self.add(bundle)

    def add(self, bundle: Bundle) -> Bundle:
        if not isinstance(bundle, Bundle):
            raise TypeError("BD-0006: expected Bundle")
        self._bundles[bundle.name] = bundle
        return bundle

    def get(self, name: str) -> Optional[Bundle]:
        return self._bundles.get(name)

    def all(self) -> List[Bundle]:
        return list(self._bundles.values())

    def to_dict(self) -> Dict[str, Any]:
        return {name: bundle.to_dict() for name, bundle in self._bundles.items()}

    def __len__(self) -> int:
        return len(self._bundles)
