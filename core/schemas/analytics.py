"""Pydantic schemas for M63 Consolidated Analytics & Reporting."""

from __future__ import annotations

from decimal import Decimal
from typing import Dict

from pydantic import BaseModel, Field


class BranchMetricRequest(BaseModel):
    branch_code: str = Field(min_length=1)
    name: str = Field(min_length=1)
    value: Decimal


class BranchMetricsSetRequest(BaseModel):
    branch_code: str = Field(min_length=1)
    metrics: Dict[str, Decimal]


class ScorecardRequest(BaseModel):
    weights: Dict[str, Decimal]


class AnalyticsIncomeRequest(BaseModel):
    amount: Decimal
    business_line: str = "veg"


class AnalyticsExpenseRequest(BaseModel):
    amount: Decimal
    category: str = "other"
    business_line: str = "veg"
