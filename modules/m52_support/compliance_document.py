"""M52 Support — compliance_document.

Purpose
-------
Compliance document (licence, registration, filing) with expiry and status.

Boundary
--------
* Compliance document record only. No filing (see M40).

Code → tests/modules/m52_support/test_compliance_document.py · 🔒 locked (M52).
"""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Any, Dict, Optional

_STATUSES = {"active", "archived"}


class ComplianceDocument:
    """A compliance document record."""

    def __init__(
        self,
        title: str,
        doc_type: str,
        *,
        expiry: Optional[dt.date] = None,
        status: str = "active",
    ) -> None:
        if not title.strip():
            raise ValueError("CDO-0001: title cannot be empty")
        if not doc_type.strip():
            raise ValueError("CDO-0002: doc_type cannot be empty")
        if status not in _STATUSES:
            raise ValueError(f"CDO-0003: invalid status {status!r}")
        self.document_id = uuid.uuid4().hex
        self.title = title.strip()
        self.doc_type = doc_type.strip()
        self.expiry = expiry
        self.status = status

    def is_expired(self, on: dt.date) -> bool:
        return self.expiry is not None and on > self.expiry

    def archive(self) -> None:
        self.status = "archived"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "document_id": self.document_id,
            "title": self.title,
            "doc_type": self.doc_type,
            "expiry": self.expiry.isoformat() if self.expiry else None,
            "status": self.status,
        }
