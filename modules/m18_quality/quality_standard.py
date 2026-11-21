"""M18 Quality & Food Safety — quality_standard.

Purpose
-------
A quality standard with named parameters and target values.

Boundary
--------
* Reference data only.

Code → tests/modules/m18_quality/test_quality_standard.py · 🔒 locked (M18).
"""

from __future__ import annotations

from typing import Any, Dict, Optional


class QualityStandard:
    def __init__(self, standard_id: str, name: str, *, parameters: Optional[Dict[str, Any]] = None) -> None:
        if not standard_id.strip():
            raise ValueError("QS-0001: standard_id cannot be empty")
        if not name.strip():
            raise ValueError("QS-0002: name cannot be empty")
        self.standard_id = standard_id.strip()
        self.name = name.strip()
        self.parameters: Dict[str, Any] = dict(parameters or {})

    def add_parameter(self, key: str, value: Any) -> None:
        self.parameters[key] = value

    def get_parameter(self, key: str) -> Any:
        return self.parameters.get(key)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "standard_id": self.standard_id,
            "name": self.name,
            "parameters": dict(self.parameters),
        }
