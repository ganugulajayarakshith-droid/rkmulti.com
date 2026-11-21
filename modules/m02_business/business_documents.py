"""M02 Business Management — business_documents.

Purpose
-------
Registry of business documents (licences, registrations, certificates)
with expiry tracking and renewal reminders.

Boundary
--------
* Reference data + date logic. No business logic.

Code → tests/modules/m02_business/test_business_documents.py · 🔒 locked (M02).
"""

from __future__ import annotations

import datetime as dt
from typing import Any, Dict, List, Optional, Union

DateLike = Union[dt.date, str]

_VALID_TYPES = {"licence", "registration", "certificate", "permit", "insurance", "agreement"}
_VALID_STATUS = {"active", "expired", "revoked", "pending"}


def _coerce_date(value: Optional[DateLike]) -> Optional[dt.date]:
    if value is None:
        return None
    if isinstance(value, dt.date):
        return value
    return dt.date.fromisoformat(value)


class BusinessDocument:
    def __init__(
        self,
        doc_type: str,
        document_number: str,
        *,
        issuing_authority: Optional[str] = None,
        issued_date: Optional[DateLike] = None,
        expiry_date: Optional[DateLike] = None,
        status: str = "active",
    ) -> None:
        if doc_type not in _VALID_TYPES:
            raise ValueError(f"BD-0001: invalid doc_type {doc_type!r}")
        if not document_number.strip():
            raise ValueError("BD-0002: document_number cannot be empty")
        if status not in _VALID_STATUS:
            raise ValueError(f"BD-0003: invalid status {status!r}")
        self.doc_type = doc_type
        self.document_number = document_number.strip()
        self.issuing_authority = issuing_authority
        self.issued_date = _coerce_date(issued_date)
        self.expiry_date = _coerce_date(expiry_date)
        self.status = status

    def days_to_expiry(self, now: Optional[DateLike] = None) -> Optional[int]:
        if self.expiry_date is None:
            return None
        today = _coerce_date(now) or dt.date.today()
        return (self.expiry_date - today).days

    def is_expired(self, now: Optional[DateLike] = None) -> bool:
        days = self.days_to_expiry(now)
        return days is not None and days < 0

    def is_expiring_soon(self, days: int = 30, now: Optional[DateLike] = None) -> bool:
        remaining = self.days_to_expiry(now)
        return remaining is not None and 0 <= remaining <= days

    def to_dict(self) -> Dict[str, Any]:
        return {
            "doc_type": self.doc_type,
            "document_number": self.document_number,
            "issuing_authority": self.issuing_authority,
            "issued_date": self.issued_date.isoformat() if self.issued_date else None,
            "expiry_date": self.expiry_date.isoformat() if self.expiry_date else None,
            "status": self.status,
        }


class BusinessDocumentRegistry:
    def __init__(self) -> None:
        self._documents: Dict[str, BusinessDocument] = {}

    def add(self, document: BusinessDocument) -> None:
        self._documents[document.doc_type] = document

    def get(self, doc_type: str) -> Optional[BusinessDocument]:
        return self._documents.get(doc_type)

    def remove(self, doc_type: str) -> bool:
        return self._documents.pop(doc_type, None) is not None

    def all(self) -> List[BusinessDocument]:
        return list(self._documents.values())

    def expired(self, now: Optional[DateLike] = None) -> List[BusinessDocument]:
        return [doc for doc in self._documents.values() if doc.is_expired(now)]

    def expiring_soon(
        self, days: int = 30, now: Optional[DateLike] = None
    ) -> List[BusinessDocument]:
        return [
            doc for doc in self._documents.values() if doc.is_expiring_soon(days, now)
        ]

    def __len__(self) -> int:
        return len(self._documents)
