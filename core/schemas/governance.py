"""Pydantic schemas for M64 Franchise Governance & Compliance."""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class PolicyCreateRequest(BaseModel):
    policy_id: str = Field(min_length=1)
    title: str = Field(min_length=1)
    category: str = "operations"
    version: str = "1.0"
    content: str = ""
    mandatory: bool = False
    owner: Optional[str] = None


class ComplianceControlCreateRequest(BaseModel):
    control_id: str = Field(min_length=1)
    policy_id: str = Field(min_length=1)
    description: str = Field(min_length=1)
    severity: str = "medium"
    frequency: str = "monthly"


class ComplianceRunRequest(BaseModel):
    franchise_id: str = Field(min_length=1)
    results: Dict[str, bool]


class RuleCreateRequest(BaseModel):
    name: str = Field(min_length=1)
    field: str = Field(min_length=1)
    operator: str = Field(min_length=1)
    value: Any
    action: str = "escalate"


class RuleEvaluateRequest(BaseModel):
    rules: List[RuleCreateRequest]
    context: Dict[str, Any]
