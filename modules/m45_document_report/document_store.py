"""M45 Document — document_store.

Purpose
-------
In-memory store for generated documents with retrieval by id.

Boundary
--------
* Storage + lookup only. Generation/rendering live elsewhere.

Code → tests/modules/m45_document_report/test_document_store.py · 🔒 locked (M45).
"""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Any, Dict, List, Optional


class DocumentStore:
    """Stores and retrieves document records."""

    def __init__(self) -> None:
        self._documents: Dict[str, Dict[str, Any]] = {}

    def put(self, content: str, *, title: str, category: str = "general", created_at: Optional[dt.date] = None) -> Dict[str, Any]:
        if not title.strip():
            raise ValueError("DST-0001: title cannot be empty")
        document_id = uuid.uuid4().hex
        record: Dict[str, Any] = {
            "document_id": document_id,
            "title": title.strip(),
            "category": category.strip() or "general",
            "content": content,
            "created_at": (created_at or dt.date.today()).isoformat(),
        }
        self._documents[document_id] = record
        return dict(record)

    def get(self, document_id: str) -> Dict[str, Any]:
        if document_id not in self._documents:
            raise KeyError(f"DST-0002: unknown document {document_id!r}")
        return dict(self._documents[document_id])

    def all(self) -> List[Dict[str, Any]]:
        return [dict(doc) for doc in self._documents.values()]

    def remove(self, document_id: str) -> None:
        if document_id not in self._documents:
            raise KeyError(f"DST-0002: unknown document {document_id!r}")
        del self._documents[document_id]

    def to_dict(self) -> Dict[str, Any]:
        return {"documents": self.all()}

    def __len__(self) -> int:
        return len(self._documents)
