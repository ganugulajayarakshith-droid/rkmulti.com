"""M55 AI Governance — ai_model_registry.

Purpose
-------
Registry of AI models with version and lifecycle status.

Boundary
--------
* Model registry only. No model execution.

Code → tests/modules/m55_ai_governance/test_ai_model_registry.py · 🔒 locked (M55).
"""

from __future__ import annotations

from typing import Any, Dict, List

_STATUSES = {"active", "deprecated", "experimental"}


class AiModelRegistry:
    """Registry of AI models."""

    def __init__(self) -> None:
        self._models: Dict[str, Dict[str, Any]] = {}

    def register(self, model_id: str, name: str, version: str, *, status: str = "active") -> Dict[str, Any]:
        if not model_id.strip():
            raise ValueError("AMR-0001: model_id cannot be empty")
        if not name.strip():
            raise ValueError("AMR-0002: name cannot be empty")
        if status not in _STATUSES:
            raise ValueError(f"AMR-0003: invalid status {status!r}")
        record = {"model_id": model_id.strip(), "name": name.strip(), "version": version.strip(), "status": status}
        self._models[model_id.strip()] = record
        return dict(record)

    def get(self, model_id: str) -> Dict[str, Any]:
        if model_id not in self._models:
            raise KeyError(f"AMR-0004: unknown model {model_id!r}")
        return dict(self._models[model_id])

    def active(self) -> List[Dict[str, Any]]:
        return [dict(m) for m in self._models.values() if m["status"] == "active"]

    def deprecate(self, model_id: str) -> None:
        self.get(model_id)
        self._models[model_id]["status"] = "deprecated"

    def to_dict(self) -> Dict[str, Any]:
        return {"models": [dict(m) for m in self._models.values()]}

    def __len__(self) -> int:
        return len(self._models)
