"""M30 WhatsApp Operations — whatsapp_template.

Purpose
-------
A WhatsApp Business templated message with variable rendering.

Boundary
--------
* Template data + rendering.

Code → tests/modules/m30_whatsapp/test_whatsapp_template.py · 🔒 locked (M30).
"""

from __future__ import annotations

import re
from typing import List

_PLACEHOLDER_RE = re.compile(r"\{\{\s*([a-zA-Z_]\w*)\s*\}\}")


class WhatsAppTemplate:
    def __init__(self, template_name: str, *, language: str = "en", body: str = "") -> None:
        if not template_name.strip():
            raise ValueError("WT-0001: template_name cannot be empty")
        self.template_name = template_name.strip()
        self.language = language
        self.body = body

    def placeholders(self) -> List[str]:
        return list(dict.fromkeys(_PLACEHOLDER_RE.findall(self.body)))

    def render(self, **variables: str) -> str:
        def replace(match: re.Match) -> str:
            key = match.group(1)
            if key not in variables:
                raise KeyError(f"WT-0002: missing variable {key!r}")
            return str(variables[key])

        return _PLACEHOLDER_RE.sub(replace, self.body)
