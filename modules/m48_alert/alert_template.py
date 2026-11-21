"""M48 Alert — alert_template.

Purpose
-------
Renders alert message templates with ``{{ key }}`` placeholders.

Boundary
--------
* Template rendering only. No delivery (see M49).

Code → tests/modules/m48_alert/test_alert_template.py · 🔒 locked (M48).
"""

from __future__ import annotations

import re
from typing import Any, Dict

_PLACEHOLDER = re.compile(r"\{\{\s*([A-Za-z_][A-Za-z0-9_]*)\s*\}\}")


class AlertTemplate:
    """A reusable alert message template."""

    def __init__(self, name: str, body: str) -> None:
        if not name.strip():
            raise ValueError("ALT-0001: name cannot be empty")
        if not body.strip():
            raise ValueError("ALT-0002: body cannot be empty")
        self.name = name.strip()
        self.body = body

    def render(self, context: Dict[str, Any]) -> str:
        result = self.body
        for match in _PLACEHOLDER.finditer(self.body):
            key = match.group(1)
            if key not in context:
                raise ValueError(f"ALT-0003: missing context key {key!r}")
            result = result.replace(match.group(0), str(context[key]))
        return result

    def to_dict(self) -> Dict[str, Any]:
        return {"name": self.name, "body": self.body}
