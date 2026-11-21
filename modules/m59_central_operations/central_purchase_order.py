"""M59 Central Operations — central_purchase_order.

Purpose
-------
Consolidates branch requisitions into a single supplier purchase order.
Reuses M08 PurchaseOrder/PurchaseItem.

Boundary
--------
* Aggregation + consolidation. Quantity uses Decimal.

Code → tests/modules/m59_central_operations/test_central_purchase_order.py · 🔒 locked (M59).
"""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from decimal import Decimal
from typing import Any, Dict, List, Optional, Union

from modules.m08_supplier.purchase_item import PurchaseItem
from modules.m08_supplier.purchase_order import PurchaseOrder

DateLike = Union[dt.date, str]


@dataclass
class BranchRequisition:
    branch_code: str
    product_id: str
    quantity: Decimal


class CentralPurchaseOrder:
    def __init__(self, order_id: str, supplier_id: str, *, order_date: Optional[DateLike] = None) -> None:
        self._po = PurchaseOrder(order_id, supplier_id, order_date=order_date)
        self._requisitions: List[BranchRequisition] = []

    def add_requisition(self, branch_code: str, product_id: str, quantity: object) -> BranchRequisition:
        if not branch_code.strip():
            raise ValueError("CPO-0001: branch_code cannot be empty")
        if not product_id.strip():
            raise ValueError("CPO-0002: product_id cannot be empty")
        value = Decimal(str(quantity))
        if value <= 0:
            raise ValueError("CPO-0003: quantity must be > 0")
        requisition = BranchRequisition(branch_code.strip(), product_id.strip(), value)
        self._requisitions.append(requisition)
        return requisition

    def consolidated_quantities(self) -> Dict[str, Decimal]:
        totals: Dict[str, Decimal] = {}
        for requisition in self._requisitions:
            totals[requisition.product_id] = totals.get(requisition.product_id, Decimal("0")) + requisition.quantity
        return totals

    def total_requisition_quantity(self) -> Decimal:
        return sum(self.consolidated_quantities().values(), Decimal("0"))

    def requisition_count(self) -> int:
        return len(self._requisitions)

    def items_from(self, rates: Dict[str, object]) -> List[PurchaseItem]:
        items: List[PurchaseItem] = []
        for product_id, quantity in self.consolidated_quantities().items():
            if product_id not in rates:
                raise ValueError(f"CPO-0004: missing rate for product {product_id!r}")
            item = PurchaseItem(product_id, quantity, rates[product_id])
            self._po.add_item(item)
            items.append(item)
        return items

    @property
    def status(self) -> str:
        return self._po.status

    @property
    def order_id(self) -> str:
        return self._po.order_id

    def to_dict(self) -> Dict[str, Any]:
        return {
            "order_id": self._po.order_id,
            "supplier_id": self._po.supplier_id,
            "status": self._po.status,
            "requisition_count": self.requisition_count(),
            "consolidated": {product_id: str(qty) for product_id, qty in self.consolidated_quantities().items()},
            "total": str(self._po.total),
        }
