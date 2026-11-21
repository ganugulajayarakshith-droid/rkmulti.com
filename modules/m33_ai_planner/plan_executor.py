"""M33 AI Planner — plan_executor.

Purpose
-------
Executes a confirmed plan (AI never executes directly). Transitions the plan
through executing → completed and records an execution.

Boundary
--------
* Execution state transitions + execution records.

Code → tests/modules/m33_ai_planner/test_plan_executor.py · 🔒 locked (M33).
"""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Any, Dict, List, Optional

from modules.m33_ai_planner.plan_builder import Plan


class PlanExecution:
    """A record of one plan execution."""

    def __init__(
        self,
        plan_id: str,
        executed_items: List[Dict[str, Any]],
        *,
        status: str = "completed",
        executed_at: Optional[dt.datetime] = None,
        execution_id: Optional[str] = None,
    ) -> None:
        self.execution_id = execution_id or uuid.uuid4().hex
        self.plan_id = plan_id
        self.executed_items = executed_items
        self.status = status
        self.executed_at = executed_at or dt.datetime.now(dt.timezone.utc)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "execution_id": self.execution_id,
            "plan_id": self.plan_id,
            "executed_items": self.executed_items,
            "status": self.status,
            "executed_at": self.executed_at.isoformat(),
        }


class PlanExecutor:
    """Executes confirmed plans and keeps an execution log."""

    def __init__(self) -> None:
        self._executions: List[PlanExecution] = []

    def execute(self, plan: Plan) -> PlanExecution:
        if plan.status != "confirmed":
            raise ValueError("PX-0001: plan must be confirmed before execution")
        plan.status = "executing"
        plan.status = "completed"
        execution = PlanExecution(plan.plan_id, [item.to_dict() for item in plan.items])
        self._executions.append(execution)
        return execution

    def executions(self, plan_id: Optional[str] = None) -> List[PlanExecution]:
        if plan_id is None:
            return list(self._executions)
        return [e for e in self._executions if e.plan_id == plan_id]

    def __len__(self) -> int:
        return len(self._executions)
