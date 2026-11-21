"""M37 Subscription — subscription_billing.

Purpose
-------
Computes per-cycle bill amounts for subscriptions and generates billing
records (quantity × unit price).

Boundary
--------
* Billing math + records only. No payment processing.

Code → tests/modules/m37_subscription/test_subscription_billing.py · 🔒 locked (M37).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

from modules.m37_subscription.subscription import Subscription

_ZERO = Decimal("0")


class BillingRecord:
    """One generated billing cycle record."""

    def __init__(
        self,
        subscription_id: str,
        product: str,
        cycle_on: dt.date,
        amount: Decimal,
        *,
        status: str = "due",
        billing_id: Optional[str] = None,
    ) -> None:
        self.billing_id = billing_id or uuid.uuid4().hex
        self.subscription_id = subscription_id
        self.product = product
        self.cycle_on = cycle_on
        self.amount = amount
        self.status = status

    def to_dict(self) -> Dict[str, Any]:
        return {
            "billing_id": self.billing_id,
            "subscription_id": self.subscription_id,
            "product": self.product,
            "cycle_on": self.cycle_on.isoformat(),
            "amount": str(self.amount),
            "status": self.status,
        }


class SubscriptionBilling:
    """Generates billing for subscriptions."""

    def __init__(self, unit_prices: Optional[Dict[str, object]] = None) -> None:
        self._prices: Dict[str, Decimal] = {}
        for product, price in (unit_prices or {}).items():
            self.set_price(product, price)
        self._records: List[BillingRecord] = []

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"SBL-0001: invalid decimal {value!r}") from exc

    def set_price(self, product: str, price: object) -> None:
        if not product.strip():
            raise ValueError("SBL-0002: product cannot be empty")
        amount = self._dec(price)
        if amount < 0:
            raise ValueError("SBL-0003: price cannot be negative")
        self._prices[product.strip()] = amount

    def unit_price_of(self, subscription: Subscription) -> Decimal:
        if subscription.unit_price is not None:
            return subscription.unit_price
        return self._prices.get(subscription.product, _ZERO)

    def bill_amount(self, subscription: Subscription) -> Decimal:
        return (subscription.quantity * self.unit_price_of(subscription)).quantize(Decimal("0.01"))

    def generate_billing(
        self,
        subscription: Subscription,
        *,
        cycle_on: Optional[dt.date] = None,
    ) -> BillingRecord:
        record = BillingRecord(
            subscription.subscription_id,
            subscription.product,
            cycle_on or dt.date.today(),
            self.bill_amount(subscription),
        )
        self._records.append(record)
        return record

    def records(self, subscription_id: Optional[str] = None) -> List[BillingRecord]:
        if subscription_id is None:
            return list(self._records)
        return [r for r in self._records if r.subscription_id == subscription_id]

    def __len__(self) -> int:
        return len(self._records)
