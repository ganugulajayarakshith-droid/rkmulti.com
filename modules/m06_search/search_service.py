"""M06 Search & Discovery — search_service.

Purpose
-------
Orchestrates the full search pipeline: tokenise -> normalise -> synonym
expand -> spell-correct -> match -> score -> filter -> sort -> paginate.

Boundary
--------
* Owns ranking/scoring for search results.
* Uses SynonymMap, SpellCorrector, SearchLanguage as dependencies.
* Indexes in-memory documents; catalogue persistence lives elsewhere.

Code → tests/modules/m06_search/test_search_service.py · 🔒 locked (M06).
"""

from __future__ import annotations

import re
import time
import uuid
from dataclasses import dataclass, field
from decimal import Decimal
from typing import Any, Dict, Iterable, List, Optional

from modules.m06_search.search_language import SearchLanguage, detect_language
from modules.m06_search.spell_corrector import SpellCorrector
from modules.m06_search.synonym_map import SynonymMap

_TOKEN_RE = re.compile(r"[^a-zA-Z0-9\u0C00-\u0C7F]+")


@dataclass
class SearchDocument:
    """A searchable catalogue item."""

    document_id: str
    title: str
    body: str = ""
    category: str = ""
    business_line: str = ""
    sku: str = ""
    price: Optional[Decimal] = None
    attributes: Dict[str, Any] = field(default_factory=dict)


@dataclass
class SearchResult:
    document: SearchDocument
    score: float
    matched_terms: List[str] = field(default_factory=list)


@dataclass
class SearchFilters:
    category: Optional[str] = None
    business_line: Optional[str] = None
    min_price: Optional[Decimal] = None
    max_price: Optional[Decimal] = None
    in_stock: Optional[bool] = None


@dataclass
class SearchSort:
    field: str = "relevance"
    descending: bool = True


@dataclass
class SearchRequest:
    query: str
    filters: Optional[SearchFilters] = None
    sort: Optional[SearchSort] = None
    page: int = 1
    page_size: int = 20
    request_id: Optional[str] = None


@dataclass
class SearchResponse:
    query: str
    request_id: str
    language: str
    results: List[SearchResult]
    total: int
    page: int
    page_size: int
    corrected_query: Optional[str] = None
    took_ms: float = 0.0

    @property
    def total_pages(self) -> int:
        if self.page_size <= 0:
            return 0
        return max(1, (self.total + self.page_size - 1) // self.page_size)


class SearchService:
    """Search pipeline orchestrator with an in-memory document index."""

    def __init__(
        self,
        *,
        synonym_map: Optional[SynonymMap] = None,
        spell_corrector: Optional[SpellCorrector] = None,
        language: Optional[SearchLanguage] = None,
    ) -> None:
        self.synonym_map = synonym_map or SynonymMap.with_defaults()
        self.spell_corrector = spell_corrector or SpellCorrector()
        self.language = language or SearchLanguage()
        self._documents: Dict[str, SearchDocument] = {}
        for term in self.synonym_map.all_terms():
            self.spell_corrector.add_word(self.language.normalize(term))

    # -- indexing --------------------------------------------------------
    def index(self, document: SearchDocument) -> None:
        if not document.document_id:
            raise ValueError("SS-0002: document_id cannot be empty")
        self._documents[document.document_id] = document
        for token in self._doc_tokens(document):
            self.spell_corrector.add_word(token)

    def index_many(self, documents: Iterable[SearchDocument]) -> None:
        for doc in documents:
            self.index(doc)

    def remove(self, document_id: str) -> bool:
        return self._documents.pop(document_id, None) is not None

    def clear(self) -> None:
        self._documents.clear()

    def document_count(self) -> int:
        return len(self._documents)

    # -- search ----------------------------------------------------------
    def search(self, request: SearchRequest) -> SearchResponse:
        if request.page < 1:
            raise ValueError("SS-0003: page must be >= 1")
        if request.page_size < 1:
            raise ValueError("SS-0004: page_size must be >= 1")
        started = time.perf_counter()
        query = (request.query or "").strip()
        lang = detect_language(query).value if query else "unknown"
        tokens = self._analyze(query) if query else []
        scored = self._match_and_score(tokens, request.filters)
        scored = self._sort(scored, request.sort)
        total = len(scored)
        page_items = self._paginate(scored, request.page, request.page_size)
        corrected = self._corrected_query(query) if query else None
        took_ms = round((time.perf_counter() - started) * 1000, 2)
        return SearchResponse(
            query=query,
            request_id=request.request_id or uuid.uuid4().hex,
            language=lang,
            results=page_items,
            total=total,
            page=request.page,
            page_size=request.page_size,
            corrected_query=corrected,
            took_ms=took_ms,
        )

    # -- internals -------------------------------------------------------
    def _tokenize(self, text: str) -> List[str]:
        return [t for t in _TOKEN_RE.split(text.lower()) if t]

    def _analyze(self, query: str) -> List[str]:
        expanded: set = set()
        for token in self._tokenize(query):
            expanded |= self.synonym_map.expand(token)
        out: List[str] = []
        seen: set = set()
        for term in expanded:
            normalized = self.language.normalize(term)
            corrected = self.spell_corrector.correct(normalized) or normalized
            if corrected not in seen:
                seen.add(corrected)
                out.append(corrected)
        return out

    def _corrected_query(self, query: str) -> Optional[str]:
        normalized = [self.language.normalize(t) for t in self._tokenize(query)]
        corrected = [self.spell_corrector.correct(t) or t for t in normalized]
        joined = " ".join(corrected)
        original = " ".join(normalized)
        return joined if joined != original else None

    def _doc_tokens(self, document: SearchDocument) -> List[str]:
        text = f"{document.title} {document.body}"
        return [self.language.normalize(t) for t in self._tokenize(text)]

    def _match_and_score(
        self, tokens: List[str], filters: Optional[SearchFilters]
    ) -> List[SearchResult]:
        results: List[SearchResult] = []
        for doc in self._documents.values():
            if not self._passes_filters(doc, filters):
                continue
            score, matched = self._score(doc, tokens)
            if score > 0:
                results.append(SearchResult(doc, score, matched))
        return results

    def _score(self, document: SearchDocument, tokens: List[str]) -> tuple:
        title_tokens = set(self._tokenize(self.language.normalize(document.title)))
        body_tokens = (
            set(self._tokenize(self.language.normalize(document.body)))
            if document.body
            else set()
        )
        body_tokens -= title_tokens
        sku = document.sku.strip().lower()
        score = 0.0
        matched: List[str] = []
        for token in tokens:
            if token in title_tokens:
                score += 10.0
                matched.append(token)
            elif any(tt.startswith(token) for tt in title_tokens):
                score += 6.0
                matched.append(token)
            elif token in body_tokens:
                score += 3.0
                matched.append(token)
            elif sku and token in sku:
                score += 5.0
                matched.append(token)
        return score, matched

    def _passes_filters(
        self, document: SearchDocument, filters: Optional[SearchFilters]
    ) -> bool:
        if filters is None:
            return True
        if filters.category and document.category != filters.category:
            return False
        if filters.business_line and document.business_line != filters.business_line:
            return False
        if filters.min_price is not None and (
            document.price is None or document.price < filters.min_price
        ):
            return False
        if filters.max_price is not None and (
            document.price is None or document.price > filters.max_price
        ):
            return False
        if filters.in_stock is not None:
            if bool(document.attributes.get("in_stock", True)) != filters.in_stock:
                return False
        return True

    def _sort(
        self, results: List[SearchResult], sort: Optional[SearchSort]
    ) -> List[SearchResult]:
        if sort is None:
            sort = SearchSort()
        if sort.field == "relevance":
            results.sort(key=lambda r: r.score, reverse=sort.descending)
        elif sort.field == "price":
            priced = [r for r in results if r.document.price is not None]
            unpriced = [r for r in results if r.document.price is None]
            priced.sort(key=lambda r: r.document.price, reverse=sort.descending)
            results = priced + unpriced
        elif sort.field == "title":
            results.sort(
                key=lambda r: r.document.title.lower(), reverse=sort.descending
            )
        else:
            raise ValueError(f"SS-0005: unknown sort field {sort.field!r}")
        return results

    def _paginate(
        self, results: List[SearchResult], page: int, page_size: int
    ) -> List[SearchResult]:
        start = (page - 1) * page_size
        return results[start : start + page_size]
