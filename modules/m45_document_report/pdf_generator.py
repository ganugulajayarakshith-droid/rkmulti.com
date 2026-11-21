"""M45 Document — pdf_generator.

Purpose
-------
Produces a deterministic PDF payload (title, content, page estimate, byte size,
and a content digest) for a rendered document.

Boundary
--------
* Payload metadata + digest only. Real PDF rendering is pluggable later.

Code → tests/modules/m45_document_report/test_pdf_generator.py · 🔒 locked (M45).
"""

from __future__ import annotations

import hashlib
from typing import Any, Dict


class PdfGenerator:
    """Generates a PDF-style document payload."""

    def __init__(self, page_chars: int = 1000) -> None:
        if page_chars <= 0:
            raise ValueError("PDF-0001: page_chars must be positive")
        self.page_chars = page_chars

    def generate(self, *, title: str, content: str) -> Dict[str, Any]:
        if not title.strip():
            raise ValueError("PDF-0002: title cannot be empty")
        payload = content.encode("utf-8")
        page_count = max(1, -(-len(payload) // self.page_chars))
        digest = hashlib.sha256(payload).hexdigest()
        return {
            "title": title.strip(),
            "content": content,
            "size_bytes": len(payload),
            "page_count": page_count,
            "digest": digest,
        }

    def __len__(self) -> int:
        return self.page_chars
