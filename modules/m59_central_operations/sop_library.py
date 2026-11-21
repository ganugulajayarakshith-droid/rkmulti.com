"""M59 Central Operations — sop_library.

Purpose
-------
Registry of SOPs with versioned document persistence, reusing M45
DocumentStore for the underlying documents.

Boundary
--------
* Storage + lookup. SOP data lives in sop.py.

Code → tests/modules/m59_central_operations/test_sop_library.py · 🔒 locked (M59).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from modules.m45_document_report.document_store import DocumentStore
from modules.m59_central_operations.sop import Sop


class SopLibrary:
    def __init__(self, store: Optional[DocumentStore] = None) -> None:
        self._store = store if store is not None else DocumentStore()
        self._sops: Dict[str, Sop] = {}
        self._documents: Dict[str, str] = {}

    def publish(self, sop: Sop) -> Sop:
        if sop.sop_id in self._sops:
            raise ValueError(f"SLIB-0001: sop already exists {sop.sop_id!r}")
        document = self._store.put(sop.content, title=sop.title, category=sop.category)
        self._documents[sop.sop_id] = document["document_id"]
        self._sops[sop.sop_id] = sop
        return sop

    def get(self, sop_id: str) -> Optional[Sop]:
        return self._sops.get(sop_id)

    def by_category(self, category: str) -> List[Sop]:
        return [sop for sop in self._sops.values() if sop.category == category]

    def by_status(self, status: str) -> List[Sop]:
        return [sop for sop in self._sops.values() if sop.status == status]

    def all(self) -> List[Sop]:
        return list(self._sops.values())

    def document_for(self, sop_id: str) -> Dict[str, Any]:
        document_id = self._documents.get(sop_id)
        if document_id is None:
            raise KeyError(f"SLIB-0002: unknown sop {sop_id!r}")
        return self._store.get(document_id)

    def count(self) -> int:
        return len(self._sops)

    def __len__(self) -> int:
        return len(self._sops)
