"""Pydantic schemas for M65 Restaurant / Menu / Kitchen Order Queue (KOT)."""

from __future__ import annotations

from decimal import Decimal
from typing import List, Optional

from pydantic import BaseModel, Field


class RestaurantCreateRequest(BaseModel):
    restaurant_id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    area: Optional[str] = None
    is_open: bool = True
    prep_time_mins: int = 0


class MenuItemCreateRequest(BaseModel):
    item_id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    price: Decimal
    category: Optional[str] = None
    is_veg: bool = True
    is_available: bool = True


class KotItemRequest(BaseModel):
    menu_item_id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    quantity: Decimal
    price: Decimal


class KotCreateRequest(BaseModel):
    kot_id: Optional[str] = None
    items: List[KotItemRequest]
