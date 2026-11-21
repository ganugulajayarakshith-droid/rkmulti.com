"""M15 Production & Processing — bill_of_materials.

Purpose
-------
Bill of materials: material quantities required for a product.

Boundary
--------
* BOM data. Quantity uses Decimal.

Code → tests/modules/m15_production/test_bill_of_materials.py · 🔒 locked (M15).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Optional


class BillOfMaterials:
    def __init__(self, product_id: str, *, components: Optional[Dict[str, object]] = None) -> None:
        if not product_id.strip():
            raise ValueError("BOM-0001: product_id cannot be empty")
        self.product_id = product_id.strip()
        self._components: Dict[str, Decimal] = {}
        for material_id, quantity in (components or {}).items():
            self.add_component(material_id, quantity)

    def add_component(self, material_id: str, quantity: object) -> None:
        value = Decimal(str(quantity))
        if value <= 0:
            raise ValueError("BOM-0002: quantity must be > 0")
        self._components[material_id] = value

    def remove_component(self, material_id: str) -> bool:
        return self._components.pop(material_id, None) is not None

    def components(self) -> Dict[str, Decimal]:
        return dict(self._components)

    def __len__(self) -> int:
        return len(self._components)
