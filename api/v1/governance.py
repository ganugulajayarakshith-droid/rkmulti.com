"""M64 Franchise Governance & Compliance — FastAPI router."""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from core.database import get_db
from core.schemas.governance import (
    ComplianceControlCreateRequest,
    ComplianceRunRequest,
    PolicyCreateRequest,
    RuleEvaluateRequest,
)
from core.services.exceptions import ConflictError, NotFoundError
from core.services.governance_compliance import GovernanceComplianceService

router = APIRouter(prefix="/governance", tags=["governance"])


def _service(db: Session) -> GovernanceComplianceService:
    return GovernanceComplianceService(db)


@router.post("/policies", status_code=201)
def publish_policy(req: PolicyCreateRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).publish_policy(
            req.policy_id,
            req.title,
            category=req.category,
            version=req.version,
            content=req.content,
            mandatory=req.mandatory,
            owner=req.owner,
        )
    except ConflictError as exc:
        raise HTTPException(status_code=409, detail=str(exc))
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get("/policies")
def list_policies(
    category: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    db: Session = Depends(get_db),
) -> Dict[str, Any]:
    result = _service(db).list_policies(category=category, status=status)
    return {"items": result, "count": len(result)}


@router.get("/policies/{policy_id}")
def get_policy(policy_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    result = _service(db).get_policy(policy_id)
    if result is None:
        raise HTTPException(status_code=404, detail=f"POL-0006: unknown policy {policy_id!r}")
    return result


@router.post("/policies/{policy_id}/retire")
def retire_policy(policy_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).retire_policy(policy_id)
    except NotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@router.post("/controls", status_code=201)
def add_control(req: ComplianceControlCreateRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).add_control(
            req.control_id,
            req.policy_id,
            req.description,
            severity=req.severity,
            frequency=req.frequency,
        )
    except ConflictError as exc:
        raise HTTPException(status_code=409, detail=str(exc))
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get("/controls")
def list_controls(db: Session = Depends(get_db)) -> Dict[str, Any]:
    result = _service(db).list_controls()
    return {"items": result, "count": len(result)}


@router.post("/compliance", status_code=201)
def run_compliance(req: ComplianceRunRequest, db: Session = Depends(get_db)) -> Dict[str, Any]:
    try:
        return _service(db).run_compliance(req.franchise_id, req.results)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get("/compliance/{franchise_id}")
def compliance_summary(franchise_id: str, db: Session = Depends(get_db)) -> Dict[str, Any]:
    return _service(db).compliance_summary(franchise_id)


@router.post("/rules/evaluate")
def evaluate_rules(req: RuleEvaluateRequest, db: Session = Depends(get_db)) -> List[Dict[str, Any]]:
    rules = [rule.model_dump() for rule in req.rules]
    try:
        return _service(db).evaluate_rules(rules, req.context)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get("/audit")
def audit_logs(db: Session = Depends(get_db)) -> Dict[str, Any]:
    result = _service(db).audit_logs()
    return {"items": result, "count": len(result)}
