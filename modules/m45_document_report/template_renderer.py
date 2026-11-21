"""M45 Document — template_renderer.

Purpose
-------
Renders a text template by substituting ``{{ key }}`` placeholders from a
context mapping.

Boundary
--------
* String substitution only. No persistence or PDF concerns.

Code → tests/modules/m45_document_report/test_template_renderer.py · 🔒 locked (M45).
"""

from __future__ import annotations

import re
from typing import Any, Dict, List

_PLACEHOLDER = re.compile(r"\{\{\s*([A-Za-z_][A-Za-z0-9_]*)\s*\}\}")


class TemplateRenderer:
    """Renders templates against a context dictionary."""

    def render(self, template: str, context: Dict[str, Any], *, strict: bool = True) -> str:
        if not template:
            raise ValueError("TPL-0001: template cannot be empty")
        result = template
        for match in _PLACEHOLDER.finditer(template):
            key = match.group(1)
            if key not in context:
                if strict:
                    raise ValueError(f"TPL-0002: missing context key {key!r}")
                continue
            result = result.replace(match.group(0), str(context[key]))
        return result

    def placeholders(self, template: str) -> List[str]:
        """Return the distinct placeholder keys found in the template."""
        return sorted({m.group(1) for m in _PLACEHOLDER.finditer(template)})

    def __len__(self) -> int:
        return 0
