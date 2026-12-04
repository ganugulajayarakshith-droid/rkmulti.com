"""M65 Restaurant / Menu / Kitchen Order Queue (KOT) — FastAPI router."""

from __future__ import annotations

from typing import Any, Dict

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from core.database import get_db
from core.schemas.restaurant import (
    KotCreateRequest,
    MenuItemCreateRequest,
    RestaurantCreateRequest,
)
from core.services.exceptions import ConflictError, NotFoundError
from core.services.restaurant_management import RestaurantManagementService

router = APIRouter(tags=["restaurants"])


def _service(db: Session) -> RestaurantManagementService:
    return RestaurantManagementService(db)


@router.post("/restaurants", status_code=201)
def create_restaurant(req: RestaurantCreateRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).create_restaurant(
            req.restaurant_id,
            req.name,
            area=req.area,
            is_open=req.is_open,
            prep_time_mins=req.prep_time_mins,
        )
    except ConflictError as exc:
        raise HTTPException(status_code=409, detail=str(exc))
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get("/restaurants")
def list_restaurants(db: Session = Depends(get_db)) -> Dict[str, Any]:
    result = _service(db).list_restaurants()
    return {"items": result, "count": len(result)}


@router.get("/restaurants/{restaurant_id}")
def get_restaurant(restaurant_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).get_restaurant(restaurant_id)
    except NotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@router.post("/restaurants/{restaurant_id}/menu", status_code=201)
def add_menu_item(
    restaurant_id: str, req: MenuItemCreateRequest, db: Session = Depends(get_db)
) -> Dict[str, Any]:
    try:
        return _service(db).add_menu_item(
            restaurant_id,
            req.item_id,
            req.name,
            req.price,
            category=req.category,
            is_veg=req.is_veg,
            is_available=req.is_available,
        )
    except NotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    except ConflictError as exc:
        raise HTTPException(status_code=409, detail=str(exc))
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get("/restaurants/{restaurant_id}/menu")
def list_menu_items(restaurant_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        result = _service(db).list_menu_items(restaurant_id)
    except NotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    return {"items": result, "count": len(result)}


@router.post("/restaurants/{restaurant_id}/kot", status_code=201)
def create_kot(restaurant_id: str, req: KotCreateRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).create_kot(restaurant_id, req.items, kot_id=req.kot_id)
    except NotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get("/restaurants/{restaurant_id}/kot")
def list_kots(restaurant_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        result = _service(db).list_active_kots(restaurant_id)
    except NotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    return {"items": result, "count": len(result)}


@router.get("/restaurants/{restaurant_id}/kot/{kot_id}")
def get_kot(restaurant_id: str, kot_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).get_kot(restaurant_id, kot_id)
    except NotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@router.post("/restaurants/{restaurant_id}/toggle")
def toggle_restaurant(restaurant_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).toggle_restaurant(restaurant_id)
    except NotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@router.post("/restaurants/{restaurant_id}/menu/{item_id}/toggle")
def toggle_menu_item(restaurant_id: str, item_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).toggle_menu_item(restaurant_id, item_id)
    except NotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@router.post("/restaurants/{restaurant_id}/kot/{kot_id}/advance")
def advance_kot(restaurant_id: str, kot_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).advance_kot(restaurant_id, kot_id)
    except NotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    except ConflictError as exc:
        raise HTTPException(status_code=409, detail=str(exc))
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
