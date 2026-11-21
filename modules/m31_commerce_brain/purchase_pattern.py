"""M31 Personal Commerce Brain — purchase_pattern.

Purpose
-------
Learned purchasing pattern for a customer + product + business line:
typical quantity, unit, spend, and cadence (days between purchases).

Boundary
--------
* Pattern data + summary math (averages, next-expected date).
* No prediction of future demand beyond cadence; M32 owns that.

Code → tests/modules/m31_commerce_brain/test_purchase_pattern.py · 🔒 locked (M31).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional, Tuple

from modules.m02_business.business_line import BusinessLine

_ZERO = Decimal("0")


class PurchasePattern:
    """One customer's recurring purchase behaviour for one product."""

    def __init__(
        self,
        customer_id: str,
        product: str,
        *,
        business_line: str = "kirana",
        unit: str = "unit",
        quantity: Optional[object] = None,
        amount: Optional[object] = None,
        last_purchase_on: Optional[dt.date] = None,
    ) -> None:
        if not customer_id.strip():
            raise ValueError("PP-0001: customer_id cannot be empty")
        if not product.strip():
            raise ValueError("PP-0002: product cannot be empty")
        self.customer_id = customer_id.strip()
        self.product = product.strip()
        self.business_line = BusinessLine.parse(business_line).value
        self.unit = unit
        self.purchase_count = 0
        self._quantity_total = _ZERO
        self._amount_total = _ZERO
        self._first_purchase_on: Optional[dt.date] = None
        self.last_purchase_on = last_purchase_on
        self._days_between_sum = 0
        if quantity is not None or amount is not None:
            self.record_purchase(
                quantity if quantity is not None else "0",
                amount if amount is not None else "0",
                on=last_purchase_on,
            )

    @staticmethod
    def _to_decimal(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"PP-0003: invalid decimal {value!r}") from exc

    def record_purchase(
        self,
        quantity: object,
        amount: object = "0",
        *,
        on: Optional[dt.date] = None,
    ) -> None:
        qty = self._to_decimal(quantity)
        amt = self._to_decimal(amount)
        if qty < 0 or amt < 0:
            raise ValueError("PP-0004: quantity/amount cannot be negative")
        purchase_on = on or dt.date.today()
        if self.purchase_count > 0 and self.last_purchase_on is not None:
            self._days_between_sum += (purchase_on - self.last_purchase_on).days
        if self._first_purchase_on is None:
            self._first_purchase_on = purchase_on
        self.last_purchase_on = purchase_on
        self.purchase_count += 1
        self._quantity_total += qty
        self._amount_total += amt

    @property
    def average_quantity(self) -> Decimal:
        if self.purchase_count == 0:
            return _ZERO
        return (self._quantity_total / self.purchase_count).quantize(Decimal("0.01"))

    @property
    def average_amount(self) -> Decimal:
        if self.purchase_count == 0:
            return _ZERO
        return (self._amount_total / self.purchase_count).quantize(Decimal("0.01"))

    @property
    def days_between(self) -> int:
        if self.purchase_count < 2:
            return 0
        return round(self._days_between_sum / (self.purchase_count - 1))

    def next_expected_on(self, cycle_days: int) -> dt.date:
        if self.last_purchase_on is None:
            return dt.date.today()
        return self.last_purchase_on + dt.timedelta(days=cycle_days)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "customer_id": self.customer_id,
            "product": self.product,
            "business_line": self.business_line,
            "unit": self.unit,
            "purchase_count": self.purchase_count,
            "average_quantity": str(self.average_quantity),
            "average_amount": str(self.average_amount),
            "days_between": self.days_between,
            "last_purchase_on": self.last_purchase_on.isoformat() if self.last_purchase_on else None,
        }


class PurchasePatternStore:
    """Registry of purchase patterns keyed by customer_id + product."""

    def __init__(self) -> None:
        self._patterns: Dict[Tuple[str, str], PurchasePattern] = {}

    @staticmethod
    def _key(customer_id: str, product: str) -> Tuple[str, str]:
        return (customer_id, product)

    def get(self, customer_id: str, product: str) -> Optional[PurchasePattern]:
        return self._patterns.get(self._key(customer_id, product))

    def record(
        self,
        customer_id: str,
        product: str,
        quantity: object,
        amount: object = "0",
        *,
        business_line: str = "kirana",
        unit: str = "unit",
        on: Optional[dt.date] = None,
    ) -> PurchasePattern:
        pattern = self.get(customer_id, product)
        if pattern is None:
            pattern = PurchasePattern(customer_id, product, business_line=business_line, unit=unit)
            self._patterns[self._key(customer_id, product)] = pattern
        pattern.record_purchase(quantity, amount, on=on)
        return pattern

    def for_customer(self, customer_id: str) -> List[PurchasePattern]:
        return [p for p in self._patterns.values() if p.customer_id == customer_id]

    def all(self) -> List[PurchasePattern]:
        return list(self._patterns.values())

    def to_dict(self) -> List[Dict[str, Any]]:
        return [p.to_dict() for p in self._patterns.values()]

    def __len__(self) -> int:
        return len(self._patterns)
