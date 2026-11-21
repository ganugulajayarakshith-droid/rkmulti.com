"""Tests for M37 Subscription — subscription_billing."""

from __future__ import annotations

import datetime as dt
import unittest
from decimal import Decimal

from modules.m37_subscription.subscription import Subscription
from modules.m37_subscription.subscription_billing import SubscriptionBilling


class SubscriptionBillingTests(unittest.TestCase):
    def test_bill_amount_uses_subscription_price(self) -> None:
        subscription = Subscription("c1", "water", "ro_water", "2", "can", "weekly", unit_price="20")
        billing = SubscriptionBilling({"water": "15"})
        self.assertEqual(billing.bill_amount(subscription), Decimal("40.00"))

    def test_bill_amount_uses_price_map(self) -> None:
        subscription = Subscription("c1", "water", "ro_water", "3", "can", "weekly")
        billing = SubscriptionBilling({"water": "15"})
        self.assertEqual(billing.bill_amount(subscription), Decimal("45.00"))

    def test_generate_billing(self) -> None:
        subscription = Subscription("c1", "water", "ro_water", "2", "can", "weekly", unit_price="20")
        billing = SubscriptionBilling()
        record = billing.generate_billing(subscription, cycle_on=dt.date(2024, 1, 8))
        self.assertEqual(record.amount, Decimal("40.00"))
        self.assertEqual(len(billing.records(subscription.subscription_id)), 1)

    def test_invalid_price_raises(self) -> None:
        with self.assertRaises(ValueError):
            SubscriptionBilling().set_price("water", "-1")


if __name__ == "__main__":
    unittest.main()
