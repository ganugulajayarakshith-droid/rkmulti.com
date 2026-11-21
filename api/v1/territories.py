"""M62 Territory & Geospatial Management — FastAPI router."""

from __future__ import annotations

from typing import Any, Dict

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from core.database import get_db
from core.schemas.territory import DeliveryZoneCreateRequest, ServiceabilityRequest, ServiceAreaCreateRequest
from core.services.territory_management import TerritoryManagementService

router = APIRouter(tags=["territories"])


def _service(db: Session) -> TerritoryManagementService:
    return TerritoryManagementService(db)


@router.post("/territories/service-areas", status_code=201)
def create_service_area(req: ServiceAreaCreateRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).create_area(req.area_id, req.name, pincodes=req.pincodes, cities=req.cities)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get("/territories/service-areas")
def list_service_areas(db: Session = Depends(get_db)) -> Dict[str, Any]:
    result = _service(db).list_areas()
    return {"items": result, "count": len(result)}


@router.get("/territories/service-areas/{area_id}")
def get_service_area(area_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    result = _service(db).get_area(area_id)
    if result is None:
        raise HTTPException(status_code=404, detail=f"SAR-0005: unknown service area {area_id!r}")
    return result


@router.post("/territories/delivery-zones", status_code=201)
def create_delivery_zone(req: DeliveryZoneCreateRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).create_zone(
            req.zone_id,
            req.branch_code,
            req.service_area_id,
            radius_km=req.radius_km,
            sla_days=req.sla_days,
            is_active=req.is_active,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get("/territories/delivery-zones")
def list_delivery_zones(db: Session = Depends(get_db)) -> Dict[str, Any]:
    result = _service(db).list_zones()
    return {"items": result, "count": len(result)}


@router.get("/territories/delivery-zones/{zone_id}")
def get_delivery_zone(zone_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    result = _service(db).get_zone(zone_id)
    if result is None:
        raise HTTPException(status_code=404, detail=f"DZ-0006: unknown delivery zone {zone_id!r}")
    return result


@router.post("/territories/serviceability")
def check_serviceability(req: ServiceabilityRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).serviceability(pincode=req.pincode, city=req.city)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get("/territories/coverage")
def coverage_summary(db: Session = Depends(get_db)) -> Dict[str, Any]:
    service = _service(db)
    return {"active_zones": service.active_zones(), "zones": service.list_zones()}
