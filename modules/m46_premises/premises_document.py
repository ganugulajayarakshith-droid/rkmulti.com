"""M46 Premises — premises_document.

Purpose
-------
A document attached to a premises (agreement, licence, NOC) with expiry and
file reference.

Boundary
--------
* Document metadata only. No storage engine (see M45).

Code → tests/modules/m46_premises/test_premises_document.py · 🔒 locked (M46).
"""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Any, Dict, Optional


class PremisesDocument:
    """A document associated with a premises."""

    def __init__(
        self,
        premises_id: str,
        title: str,
        doc_type: str,
        *,
        expiry_date: Optional[dt.date] = None,
        file_ref: str = "",
    ) -> None:
        if not premises_id.strip():
            raise ValueError("PDC-0001: premises_id cannot be empty")
        if not title.strip():
            raise ValueError("PDC-0002: title cannot be empty")
        if not doc_type.strip():
            raise ValueError("PDC-0003: doc_type cannot be empty")
        self.document_id = uuid.uuid4().hex
        self.premises_id = premises_id.strip()
        self.title = title.strip()
        self.doc_type = doc_type.strip()
        self.expiry_date = expiry_date
        self.file_ref = file_ref.strip()

    def is_expired(self, on: dt.date) -> bool:
        return self.expiry_date is not None and on > self.expiry_date

    def days_to_expiry(self, on: dt.date) -> Optional[int]:
        if self.expiry_date is None:
            return None
        return (self.expiry_date - on).days

    def to_dict(self) -> Dict[str, Any]:
        return {
            "document_id": self.document_id,
            "premises_id": self.premises_id,
            "title": self.title,
            "doc_type": self.doc_type,
            "expiry_date": self.expiry_date.isoformat() if self.expiry_date else None,
            "file_ref": self.file_ref,
        }
