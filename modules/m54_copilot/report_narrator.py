"""M54 Copilot — report_narrator.

Purpose
-------
Turns a summary dict into a short natural-language narrative.

Boundary
--------
* Text generation only. No data access.

Code → tests/modules/m54_copilot/test_report_narrator.py · 🔒 locked (M54).
"""

from __future__ import annotations

from typing import Any, Dict


class ReportNarrator:
    """Narrates a summary into a sentence."""

    def narrate(self, title: str, summary: Dict[str, Any]) -> str:
        if not title.strip():
            raise ValueError("RNA-0001: title cannot be empty")
        return (
            f"{title.strip()}: total {summary.get('total', '0')}, "
            f"average {summary.get('average', '0')}, "
            f"best {summary.get('best', 'n/a')}, worst {summary.get('worst', 'n/a')}."
        )
