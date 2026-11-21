"""M07 Pricing Engine — price_history.

Purpose
-------
Records price changes per product for audit and trend analysis.

Boundary
--------
* Pricing audit log. Money uses Decimal.

Code → tests/modules/m07_pricing/test_price_history.py · 🔒 locked (M07).
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from decimal import Decimal
from typing import Dict, List, Optional


@dataclass
class PriceChange:
    product_id: str
    old_price: Decimal
    new_price: Decimal
    source: Optional[str] = None
    changed_at: float = field(default_factory=time.time)
    change_id: str = field(default_factory=lambda: uuid.uuid4().hex)


class PriceHistory:
    def __init__(self) -> None:
        self._changes: Dict[str, List[PriceChange]] = {}

    def record(
        self,
        product_id: str,
        old_price: object,
        new_price: object,
        source: Optional[str] = None,
    ) -> PriceChange:
        if not product_id.strip():
            raise ValueError("PH-0001: product_id cannot be empty")
        change = PriceChange(
            product_id=product_id.strip(),
            old_price=Decimal(str(old_price)),
            new_price=Decimal(str(new_price)),
            source=source,
        )
        self._changes.setdefault(change.product_id, []).append(change)
        return change

    def changes_for(self, product_id: str) -> List[PriceChange]:
        return list(self._changes.get(product_id, []))

    def latest(self, product_id: str) -> Optional[PriceChange]:
        changes = self._changes.get(product_id)
        if not changes:
            return None
        return changes[-1]

    def __len__(self) -> int:
        return sum(len(v) for v in self._changes.values())
