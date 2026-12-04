"""M65 Restaurant — persistence-aware service.

Orchestrates restaurant registration, menu item management, and the kitchen
order queue (KOT). Business rules live in ``modules.m65_restaurant``; state is
persisted through ``core.repositories.RestaurantRepository``.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from sqlalchemy.orm import Session

from core.repositories import RestaurantRepository
from core.services.exceptions import ConflictError, NotFoundError
from modules.m65_restaurant.kitchen_order import KitchenOrder, KotItem
from modules.m65_restaurant.menu_item import MenuItem
from modules.m65_restaurant.restaurant import Restaurant


def _kot_item(raw: object) -> KotItem:
    if isinstance(raw, dict):
        return KotItem(raw["menu_item_id"], raw["name"], raw["quantity"], raw["price"])
    return KotItem(raw.menu_item_id, raw.name, raw.quantity, raw.price)  # type: ignore[attr-defined]


class RestaurantManagementService:
    def __init__(self, session: Session) -> None:
        self.repo = RestaurantRepository(session)

    # -- restaurants ---------------------------------------------------------
    def create_restaurant(
        self,
        restaurant_id: str,
        name: str,
        *,
        area: Optional[str] = None,
        is_open: bool = True,
        prep_time_mins: int = 0,
    ) -> Dict[str, Any]:
        restaurant = Restaurant(
            restaurant_id, name, area=area, is_open=is_open, prep_time_mins=prep_time_mins
        )  # validates
        if self.repo.get_restaurant(restaurant.restaurant_id) is not None:
            raise ConflictError(f"RST-0005: restaurant already exists {restaurant.restaurant_id!r}")
        return self.repo.add_restaurant(restaurant).to_dict()

    def list_restaurants(self) -> List[Dict[str, Any]]:
        return [r.to_dict() for r in self.repo.list_restaurants()]

    def get_restaurant(self, restaurant_id: str) -> Dict[str, Any]:
        restaurant = self.repo.get_restaurant(restaurant_id)
        if restaurant is None:
            raise NotFoundError(f"RST-0004: unknown restaurant {restaurant_id!r}")
        return restaurant.to_dict()

    def toggle_restaurant(self, restaurant_id: str) -> Dict[str, Any]:
        restaurant = self.repo.get_restaurant(restaurant_id)
        if restaurant is None:
            raise NotFoundError(f"RST-0004: unknown restaurant {restaurant_id!r}")
        updated = self.repo.update_restaurant(restaurant_id, is_open=not restaurant.is_open)
        return updated.to_dict()

    # -- menu ----------------------------------------------------------------
    def add_menu_item(
        self,
        restaurant_id: str,
        item_id: str,
        name: str,
        price: object,
        *,
        category: Optional[str] = None,
        is_veg: bool = True,
        is_available: bool = True,
    ) -> Dict[str, Any]:
        self._require_restaurant(restaurant_id)
        item = MenuItem(
            item_id, restaurant_id, name, price, category=category, is_veg=is_veg, is_available=is_available
        )
        if self.repo.get_menu_item(item.item_id) is not None:
            raise ConflictError(f"MEN-0006: menu item already exists {item.item_id!r}")
        return self.repo.add_menu_item(item).to_dict()

    def list_menu_items(self, restaurant_id: str) -> List[Dict[str, Any]]:
        self._require_restaurant(restaurant_id)
        return [i.to_dict() for i in self.repo.list_menu_items(restaurant_id)]

    def toggle_menu_item(self, restaurant_id: str, item_id: str) -> Dict[str, Any]:
        self._require_restaurant(restaurant_id)
        item = self.repo.get_menu_item(item_id)
        if item is None or item.restaurant_id != restaurant_id:
            raise NotFoundError(f"MEN-0005: unknown menu item {item_id!r}")
        updated = self.repo.update_menu_item(item_id, is_available=not item.is_available)
        return updated.to_dict()

    # -- kitchen order queue (KOT) -------------------------------------------
    def create_kot(
        self, restaurant_id: str, items: List[object], *, kot_id: Optional[str] = None
    ) -> Dict[str, Any]:
        self._require_restaurant(restaurant_id)
        if not items:
            raise ValueError("KOT-0005: kot must contain at least one item")
        kot = KitchenOrder(kot_id, restaurant_id, items=[_kot_item(i) for i in items])
        return self.repo.add_kot(kot).to_dict()

    def list_active_kots(self, restaurant_id: str) -> List[Dict[str, Any]]:
        self._require_restaurant(restaurant_id)
        return [k.to_dict() for k in self.repo.list_kots(restaurant_id) if k.is_active]

    def advance_kot(self, restaurant_id: str, kot_id: str) -> Dict[str, Any]:
        self._require_restaurant(restaurant_id)
        kot = self.repo.get_kot(kot_id)
        if kot is None or kot.restaurant_id != restaurant_id:
            raise NotFoundError(f"KOT-0003: unknown kot {kot_id!r}")
        if not kot.is_active:
            raise ConflictError("KOT-0004: cannot advance beyond delivered")
        kot.advance()
        self.repo.save_kot(kot)
        return kot.to_dict()

    def get_kot(self, restaurant_id: str, kot_id: str) -> Dict[str, Any]:
        self._require_restaurant(restaurant_id)
        kot = self.repo.get_kot(kot_id)
        if kot is None or kot.restaurant_id != restaurant_id:
            raise NotFoundError(f"KOT-0003: unknown kot {kot_id!r}")
        return kot.to_dict()

    # -- helpers -------------------------------------------------------------
    def _require_restaurant(self, restaurant_id: str) -> None:
        if self.repo.get_restaurant(restaurant_id) is None:
            raise NotFoundError(f"RST-0004: unknown restaurant {restaurant_id!r}")
