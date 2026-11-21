"""M63 Consolidated Analytics & Reporting — FastAPI router."""

from __future__ import annotations

from typing import Any, Dict

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from core.database import get_db
from core.schemas.analytics import (
    AnalyticsExpenseRequest,
    AnalyticsIncomeRequest,
    BranchMetricRequest,
    BranchMetricsSetRequest,
    ScorecardRequest,
)
from core.services.consolidated_analytics import ConsolidatedAnalyticsService

router = APIRouter(prefix="/analytics", tags=["analytics"])


def _service(db: Session) -> ConsolidatedAnalyticsService:
    return ConsolidatedAnalyticsService(db)


@router.post("/branches/{branch_code}/metrics", status_code=201)
def set_metric(branch_code: str, req: BranchMetricRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).set_metric(req.branch_code, req.name, req.value)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.post("/branches/{branch_code}/metrics/bulk", status_code=201)
def set_metrics(branch_code: str, req: BranchMetricsSetRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).set_metrics(req.branch_code, req.metrics)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get("/branches")
def list_branches(db: Session = Depends(get_db)) -> Dict[str, Any]:
    service = _service(db)
    return {"branches": service.branches(), "totals": service.totals()}


@router.get("/metrics/{name}")
def metric_overview(name: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    service = _service(db)
    return {
        "metric": name,
        "total": service.metric_total(name),
        "branch_values": service.branch_values(name),
    }


@router.get("/metrics/{name}/compare")
def compare_metric(name: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).compare(name)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.post("/scorecards/{branch_code}")
def score_branch(branch_code: str, req: ScorecardRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).score(branch_code, req.weights)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.post("/reports/income", status_code=201)
def record_income(req: AnalyticsIncomeRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).record_income(req.amount, business_line=req.business_line)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.post("/reports/expenses", status_code=201)
def record_expense(req: AnalyticsExpenseRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).record_expense(req.amount, category=req.category, business_line=req.business_line)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get("/reports")
def consolidated_report(db: Session = Depends(get_db)) -> Dict[str, Any]:
    return _service(db).report()
