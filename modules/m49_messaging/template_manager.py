"""M49 Messaging — template_manager.

Purpose
-------
Registers and renders message templates for all channels.

Boundary
--------
* Template storage + rendering only. Channel dispatch lives in message_gateway.

Code → tests/modules/m49_messaging/test_template_manager.py · 🔒 locked (M49).
"""

from __future__ import annotations

import re
from typing import Any, Dict

_PLACEHOLDER = re.compile(r"\{\{\s*([A-Za-z_][A-Za-z0-9_]*)\s*\}\}")


class TemplateManager:
    """Manages message templates."""

    def __init__(self) -> None:
        self._templates: Dict[str, str] = {}

    def register(self, name: str, body: str) -> None:
        if not name.strip():
            raise ValueError("TPM-0001: name cannot be empty")
        if not body.strip():
            raise ValueError("TPM-0002: body cannot be empty")
        self._templates[name.strip()] = body

    def get(self, name: str) -> str:
        if name not in self._templates:
            raise KeyError(f"TPM-0003: unknown template {name!r}")
        return self._templates[name]

    def render(self, name: str, context: Dict[str, Any]) -> str:
        body = self.get(name)
        result = body
        for match in _PLACEHOLDER.finditer(body):
            key = match.group(1)
            if key not in context:
                raise ValueError(f"TPM-0004: missing context key {key!r}")
            result = result.replace(match.group(0), str(context[key]))
        return result

    def templates(self) -> Dict[str, str]:
        return dict(self._templates)

    def __len__(self) -> int:
        return len(self._templates)
