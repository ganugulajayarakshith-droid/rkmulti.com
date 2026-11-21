"""M17 Laundry Operations — laundry_pricing.

Purpose
-------
Laundry pricing: price per unit (kg/piece) per service type.

Boundary
--------
* Pricing data + line amount. Money uses Decimal.

Code → tests/modules/m17_laundry/test_laundry_pricing.py · 🔒 locked (M17).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Dict, Optional

from modules.m17_laundry.service_type import ServiceType


class LaundryPricing:
    def __init__(self) -> None:
        self._prices: Dict[str, Decimal] = {}
        self._units: Dict[str, str] = {}

    def set_price(self, service_type: str, price: object, *, unit: str = "kg") -> None:
        value = Decimal(str(price))
        if value < 0:
            raise ValueError("LP-0001: price must be >= 0")
        self._prices[ServiceType.parse(service_type).value] = value
        self._units[ServiceType.parse(service_type).value] = unit

    def get_price(self, service_type: str) -> Optional[Decimal]:
        return self._prices.get(ServiceType.parse(service_type).value)

    def calculate(self, service_type: str, quantity: object) -> Decimal:
        price = self.get_price(service_type)
        if price is None:
            raise ValueError("LP-0002: no price set for service type")
        qty = Decimal(str(quantity))
        return (qty * price).quantize(Decimal("0.01"))

    def __len__(self) -> int:
        return len(self._prices)
