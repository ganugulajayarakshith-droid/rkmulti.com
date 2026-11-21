"""M41 Loans — loan_document.

Purpose
-------
A loan document record with verification status.

Boundary
--------
* Document data only.

Code → tests/modules/m41_loans/test_loan_document.py · 🔒 locked (M41).
"""

from __future__ import annotations

import uuid
from typing import Any, Dict, Optional

_STATUSES = {"pending", "verified", "rejected"}


class LoanDocument:
    """A document attached to a loan application."""

    def __init__(
        self,
        document_type: str,
        *,
        status: str = "pending",
        reference: str = "",
        document_id: Optional[str] = None,
    ) -> None:
        if not document_type.strip():
            raise ValueError("LDC-0001: document_type cannot be empty")
        if status not in _STATUSES:
            raise ValueError(f"LDC-0002: invalid status {status!r}")
        self.document_id = document_id or uuid.uuid4().hex
        self.document_type = document_type.strip()
        self.status = status
        self.reference = reference

    def verify(self) -> None:
        self.status = "verified"

    def reject(self) -> None:
        self.status = "rejected"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "document_id": self.document_id,
            "document_type": self.document_type,
            "status": self.status,
            "reference": self.reference,
        }
