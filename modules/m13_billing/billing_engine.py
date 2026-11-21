"""M13 Billing — billing_engine.

Purpose
-------
Computes subtotal -> discount -> taxable -> tax -> grand total for a bill.

Boundary
--------
* Billing arithmetic. Money uses Decimal.

Code → tests/modules/m13_billing/test_billing_engine.py · 🔒 locked (M13).
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from modules.m13_billing.bill import Bill
from modules.m13_billing.discount_calculator import DiscountCalculator
from modules.m13_billing.tax_calculator import TaxBreakdown, TaxCalculator


@dataclass
class BillingSummary:
    subtotal: Decimal
    discount: Decimal
    taxable: Decimal
    tax_breakdown: TaxBreakdown

    @property
    def grand_total(self) -> Decimal:
        return self.taxable + self.tax_breakdown.total_tax


class BillingEngine:
    def __init__(self, tax_calculator: TaxCalculator = None, discount_calculator: DiscountCalculator = None) -> None:
        self.tax_calculator = tax_calculator or TaxCalculator()
        self.discount_calculator = discount_calculator or DiscountCalculator()

    def compute(self, bill: Bill, *, discount_percent: object = None, interstate: bool = False) -> BillingSummary:
        subtotal = bill.subtotal()
        discount = Decimal("0")
        if discount_percent is not None:
            discount = self.discount_calculator.percent(subtotal, discount_percent)
        taxable = subtotal - discount
        breakdown = self.tax_calculator.calculate(taxable, interstate=interstate)
        return BillingSummary(subtotal, discount, taxable, breakdown)
