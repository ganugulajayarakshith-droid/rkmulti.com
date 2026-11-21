"""M45 Document — document_engine.

Purpose
-------
Coordinates document generation: renders a template with a context, generates a
PDF payload, stores it, and returns a complete document record.

Boundary
--------
* Orchestration only. Rendering / PDF / store / retention live in their own files.

Code → tests/modules/m45_document_report/test_document_engine.py · 🔒 locked (M45).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from modules.m45_document_report.document_store import DocumentStore
from modules.m45_document_report.pdf_generator import PdfGenerator
from modules.m45_document_report.template_renderer import TemplateRenderer


class DocumentEngine:
    """Generates and stores documents end-to-end."""

    def __init__(self, store: Optional[DocumentStore] = None) -> None:
        self._renderer = TemplateRenderer()
        self._pdf = PdfGenerator()
        self._store = store or DocumentStore()

    def generate(self, template: str, context: Dict[str, Any], *, title: str = "", category: str = "general") -> Dict[str, Any]:
        if not template.strip():
            raise ValueError("DOC-0001: template cannot be empty")
        rendered = self._renderer.render(template, context)
        effective_title = title.strip() or category or "document"
        pdf = self._pdf.generate(title=effective_title, content=rendered)
        record = self._store.put(pdf["content"], title=effective_title, category=category)
        return {
            **record,
            "rendered": rendered,
            "page_count": pdf["page_count"],
            "size_bytes": pdf["size_bytes"],
            "digest": pdf["digest"],
        }

    def get(self, document_id: str) -> Dict[str, Any]:
        return self._store.get(document_id)

    def documents(self) -> List[Dict[str, Any]]:
        return self._store.all()

    def to_dict(self) -> Dict[str, Any]:
        return {"documents": self._store.all()}

    def __len__(self) -> int:
        return len(self._store)
