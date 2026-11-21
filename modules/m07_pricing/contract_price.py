"""M07 Pricing Engine — contract_price.

Purpose
-------
Contract price for bulk customers (hotels/restaurants/offices) with a
minimum quantity threshold.

Boundary
--------
* Pricing data + eligibility. Money uses Decimal.

Code → tests/modules/m07_pricing/test_contract_price.py · 🔒 locked (M07).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal
from typing import Any, Dict, Optional, Union

DateLike = Union[dt.date, str]


def _coerce_date(value: Optional[DateLike]) -> Optional[dt.date]:
    if value is None:
        return None
    return value if isinstance(value, dt.date) else dt.date.fromisoformat(value)


class ContractPrice:
    def __init__(
        self,
        contract_id: str,
        customer_id: str,
        product_id: str,
        price: object,
        *,
        min_quantity: object = Decimal("0"),
        effective_from: Optional[DateLike] = None,
        effective_to: Optional[DateLike] = None,
    ) -> None:
        if not contract_id.strip():
            raise ValueError("CTR-0001: contract_id cannot be empty")
        if not customer_id.strip():
            raise ValueError("CTR-0002: customer_id cannot be empty")
        if not product_id.strip():
            raise ValueError("CTR-0003: product_id cannot be empty")
        value = Decimal(str(price))
        if value < 0:
            raise ValueError("CTR-0004: price cannot be negative")
        self.contract_id = contract_id.strip()
        self.customer_id = customer_id.strip()
        self.product_id = product_id.strip()
        self.price = value
        self.min_quantity = Decimal(str(min_quantity))
        self.effective_from = _coerce_date(effective_from)
        self.effective_to = _coerce_date(effective_to)

    def applies(self, quantity: object, on: Optional[DateLike] = None) -> bool:
        if Decimal(str(quantity)) < self.min_quantity:
            return False
        today = _coerce_date(on) or dt.date.today()
        if self.effective_from and today < self.effective_from:
            return False
        if self.effective_to and today > self.effective_to:
            return False
        return True

    def to_dict(self) -> Dict[str, Any]:
        return {
            "contract_id": self.contract_id,
            "customer_id": self.customer_id,
            "product_id": self.product_id,
            "price": str(self.price),
            "min_quantity": str(self.min_quantity),
        }
