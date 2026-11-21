"""M17 Laundry Operations — laundry_consumable_usage.

Purpose
-------
Consumable usage (detergent etc.) per laundry batch.

Boundary
--------
* Usage ledger. Quantity uses Decimal.

Code → tests/modules/m17_laundry/test_laundry_consumable_usage.py · 🔒 locked (M17).
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import List


@dataclass
class ConsumableUsage:
    batch_id: str
    consumable_id: str
    quantity: Decimal


class LaundryConsumableUsage:
    def __init__(self) -> None:
        self.usages: List[ConsumableUsage] = []

    def record(self, batch_id: str, consumable_id: str, quantity: object) -> ConsumableUsage:
        value = Decimal(str(quantity))
        if value < 0:
            raise ValueError("LCU-0001: quantity must be >= 0")
        usage = ConsumableUsage(batch_id, consumable_id, value)
        self.usages.append(usage)
        return usage

    def total_for(self, consumable_id: str) -> Decimal:
        return sum((u.quantity for u in self.usages if u.consumable_id == consumable_id), Decimal("0"))

    def usages_for(self, batch_id: str) -> List[ConsumableUsage]:
        return [u for u in self.usages if u.batch_id == batch_id]

    def __len__(self) -> int:
        return len(self.usages)
