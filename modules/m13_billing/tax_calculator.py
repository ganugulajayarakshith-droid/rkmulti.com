"""M13 Billing — tax_calculator.

Purpose
-------
CGST/SGST/IGST tax computation.

Boundary
--------
* Tax arithmetic. Money uses Decimal.

Code → tests/modules/m13_billing/test_tax_calculator.py · 🔒 locked (M13).
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP

_TWO = Decimal("0.01")


@dataclass
class TaxBreakdown:
    taxable: Decimal
    cgst: Decimal
    sgst: Decimal
    igst: Decimal

    @property
    def total_tax(self) -> Decimal:
        return self.cgst + self.sgst + self.igst

    @property
    def total(self) -> Decimal:
        return self.taxable + self.total_tax


class TaxCalculator:
    def __init__(self, *, cgst_rate: object = Decimal("9"), sgst_rate: object = Decimal("9"), igst_rate: object = Decimal("18")) -> None:
        self.cgst_rate = Decimal(str(cgst_rate))
        self.sgst_rate = Decimal(str(sgst_rate))
        self.igst_rate = Decimal(str(igst_rate))

    def calculate(self, amount: object, *, interstate: bool = False) -> TaxBreakdown:
        taxable = Decimal(str(amount))
        if taxable < 0:
            raise ValueError("TAX-0001: amount must be >= 0")
        if interstate:
            igst = (taxable * self.igst_rate / Decimal("100")).quantize(_TWO, rounding=ROUND_HALF_UP)
            return TaxBreakdown(taxable, Decimal("0"), Decimal("0"), igst)
        cgst = (taxable * self.cgst_rate / Decimal("100")).quantize(_TWO, rounding=ROUND_HALF_UP)
        sgst = (taxable * self.sgst_rate / Decimal("100")).quantize(_TWO, rounding=ROUND_HALF_UP)
        return TaxBreakdown(taxable, cgst, sgst, Decimal("0"))
