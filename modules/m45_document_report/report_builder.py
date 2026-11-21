"""M45 Document — report_builder.

Purpose
-------
Builds a tabular report with headers, rows, and column totals (numeric columns
summed as Decimal).

Boundary
--------
* Report assembly only. Rendering/persistence live elsewhere.

Code → tests/modules/m45_document_report/test_report_builder.py · 🔒 locked (M45).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional


class ReportBuilder:
    """Assembles tabular reports with numeric totals."""

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"RPT-0003: invalid decimal {value!r}") from exc

    def build(self, title: str, headers: List[str], rows: List[List[object]]) -> Dict[str, Any]:
        if not title.strip():
            raise ValueError("RPT-0001: title cannot be empty")
        if not headers:
            raise ValueError("RPT-0002: headers cannot be empty")
        normalized: List[List[str]] = []
        for row in rows:
            if len(row) != len(headers):
                raise ValueError("RPT-0004: row width does not match headers")
            normalized.append([str(cell) for cell in row])
        totals: List[Optional[str]] = []
        for col in range(len(headers)):
            values = [row[col] for row in normalized]
            if values and all(self._is_numeric(v) for v in values):
                total = sum((self._dec(v) for v in values), Decimal("0"))
                totals.append(str(total))
            else:
                totals.append(None)
        return {
            "title": title.strip(),
            "headers": list(headers),
            "rows": normalized,
            "row_count": len(normalized),
            "totals": totals,
        }

    @staticmethod
    def _is_numeric(value: str) -> bool:
        try:
            Decimal(value)
            return True
        except InvalidOperation:
            return False

    def __len__(self) -> int:
        return 0
