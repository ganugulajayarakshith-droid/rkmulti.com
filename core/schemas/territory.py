"""Pydantic schemas for M62 Territory & Geospatial Management."""

from __future__ import annotations

from decimal import Decimal
from typing import List, Optional

from pydantic import BaseModel, Field


class ServiceAreaCreateRequest(BaseModel):
    area_id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    pincodes: List[str] = []
    cities: List[str] = []


class DeliveryZoneCreateRequest(BaseModel):
    zone_id: str = Field(min_length=1)
    branch_code: str = Field(min_length=1)
    service_area_id: str = Field(min_length=1)
    radius_km: Decimal = Decimal("0")
    sla_days: int = 1
    is_active: bool = True


class ServiceabilityRequest(BaseModel):
    pincode: Optional[str] = None
    city: Optional[str] = None
