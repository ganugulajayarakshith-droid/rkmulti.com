"""Pydantic schemas for M61 Franchise Finance."""

from __future__ import annotations

from decimal import Decimal
from typing import Dict, Optional

from pydantic import BaseModel, Field


class FranchiseCreateRequest(BaseModel):
    franchise_id: str = Field(min_length=1)
    name: Optional[str] = None


class IncomeRequest(BaseModel):
    amount: Decimal
    business_line: str = "veg"
    reference: str = ""


class ExpenseRequest(BaseModel):
    amount: Decimal
    category: str = "other"
    business_line: str = "veg"
    reference: str = ""


class SettlementGenerateRequest(BaseModel):
    settlement_id: str = Field(min_length=1)
    period: str = ""


class SettlementApproveRequest(BaseModel):
    approver_id: str = Field(min_length=1)


class ReconcileRequest(BaseModel):
    expected: Dict[str, Decimal]
    actual: Dict[str, Decimal]
    tolerance: Decimal = Decimal("0")
