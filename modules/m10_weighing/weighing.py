"""M10 Weighing — weighing.

Purpose
-------
A weighing event: ordered vs actual weight for variable-quantity items
(loose veg/fruit, laundry kg).

Boundary
--------
* Weigh data. Weight uses Decimal (kg).

Code → tests/modules/m10_weighing/test_weighing.py · 🔒 locked (M10).
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from decimal import Decimal
from typing import Any, Dict, Optional


@dataclass
class Weighing:
    weighing_id: str
    item_ref: str
    ordered_quantity: Decimal
    actual_weight: Decimal
    unit: str = "kg"
    scale_id: Optional[str] = None
    operator: Optional[str] = None
    weighed_at: float = field(default_factory=time.time)

    @property
    def variance(self) -> Decimal:
        return self.actual_weight - self.ordered_quantity

    def to_dict(self) -> Dict[str, Any]:
        return {
            "weighing_id": self.weighing_id,
            "item_ref": self.item_ref,
            "ordered_quantity": str(self.ordered_quantity),
            "actual_weight": str(self.actual_weight),
            "unit": self.unit,
            "variance": str(self.variance),
        }


def new_weighing(
    item_ref: str,
    ordered_quantity: object,
    actual_weight: object,
    *,
    unit: str = "kg",
    scale_id: Optional[str] = None,
    operator: Optional[str] = None,
) -> Weighing:
    return Weighing(
        weighing_id=uuid.uuid4().hex,
        item_ref=item_ref,
        ordered_quantity=Decimal(str(ordered_quantity)),
        actual_weight=Decimal(str(actual_weight)),
        unit=unit,
        scale_id=scale_id,
        operator=operator,
    )
