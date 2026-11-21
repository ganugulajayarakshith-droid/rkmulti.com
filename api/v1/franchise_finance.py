"""M61 Franchise Finance & Settlement — FastAPI router."""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from core.database import get_db
from core.schemas.franchise_finance import (
    ExpenseRequest,
    FranchiseCreateRequest,
    IncomeRequest,
    ReconcileRequest,
    SettlementApproveRequest,
    SettlementGenerateRequest,
)
from core.services.exceptions import ConflictError, NotFoundError
from core.services.franchise_finance import FranchiseFinanceService

router = APIRouter(tags=["franchise-finance"])


def _service(db: Session) -> FranchiseFinanceService:
    return FranchiseFinanceService(db)


@router.post("/franchises", status_code=201)
def register_franchise(req: FranchiseCreateRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).register_franchise(req.franchise_id, name=req.name)
    except ConflictError as exc:
        raise HTTPException(status_code=409, detail=str(exc))
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get("/franchises")
def list_franchises(db: Session = Depends(get_db)) -> Dict[str, Any]:
    result = _service(db).list_franchises()
    return {"items": result, "count": len(result)}


@router.get("/franchises/{franchise_id}")
def get_franchise(franchise_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).ledger_summary(franchise_id)
    except NotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@router.post("/franchises/{franchise_id}/income", status_code=201)
def record_income(franchise_id: str, req: IncomeRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).record_income(
            franchise_id, req.amount, business_line=req.business_line, reference=req.reference
        )
    except NotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.post("/franchises/{franchise_id}/expenses", status_code=201)
def record_expense(franchise_id: str, req: ExpenseRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).record_expense(
            franchise_id, req.amount, req.category, business_line=req.business_line, reference=req.reference
        )
    except NotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.post("/franchises/{franchise_id}/settlements", status_code=201)
def generate_settlement(
    franchise_id: str, req: SettlementGenerateRequest, db: Session = Depends(get_db)
) -> Dict[str, Any]:
    try:
        return _service(db).generate_settlement(franchise_id, req.settlement_id, period=req.period)
    except NotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.post("/settlements/reconcile")
def reconcile_settlements(req: ReconcileRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).reconcile(req.expected, req.actual, tolerance=req.tolerance)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get("/settlements")
def list_settlements(
    franchise_id: Optional[str] = Query(None, description="Filter by franchise_id"),
    db: Session = Depends(get_db),
) -> Dict[str, Any]:
    result = _service(db).list_settlements(franchise_id)
    return {"items": result, "count": len(result)}


@router.get("/settlements/{settlement_id}")
def get_settlement(settlement_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    result = _service(db).get_settlement(settlement_id)
    if result is None:
        raise HTTPException(status_code=404, detail=f"FFS-0003: unknown settlement {settlement_id!r}")
    return result


@router.post("/settlements/{settlement_id}/approve")
def approve_settlement(
    settlement_id: str, req: SettlementApproveRequest, db: Session = Depends(get_db)
) -> Dict[str, Any]:
    try:
        return _service(db).approve_settlement(settlement_id, req.approver_id)
    except NotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.post("/settlements/{settlement_id}/pay")
def pay_settlement(settlement_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).mark_settlement_paid(settlement_id)
    except NotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
