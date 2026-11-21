"""M09 Inventory — stock_audit.

Purpose
-------
Physical stock count vs system stock, producing variances.

Boundary
--------
* Audit data + variance. Quantity uses Decimal.

Code → tests/modules/m09_inventory/test_stock_audit.py · 🔒 locked (M09).
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import List, Optional

from modules.m09_inventory.inventory_manager import InventoryManager


@dataclass
class AuditResult:
    product_id: str
    system_quantity: Decimal
    counted_quantity: Decimal

    @property
    def variance(self) -> Decimal:
        return self.counted_quantity - self.system_quantity

    @property
    def has_discrepancy(self) -> bool:
        return self.variance != 0


class StockAudit:
    def __init__(self, inventory: Optional[InventoryManager] = None) -> None:
        self.inventory = inventory
        self.audits: List[AuditResult] = []

    def record_count(self, product_id: str, counted_quantity: object) -> AuditResult:
        counted = Decimal(str(counted_quantity))
        if counted < 0:
            raise ValueError("AUD-0001: counted quantity must be >= 0")
        system = self.inventory.get_level(product_id) if self.inventory else Decimal("0")
        result = AuditResult(product_id, system, counted)
        self.audits.append(result)
        return result

    def discrepancies(self) -> List[AuditResult]:
        return [a for a in self.audits if a.has_discrepancy]

    def __len__(self) -> int:
        return len(self.audits)
