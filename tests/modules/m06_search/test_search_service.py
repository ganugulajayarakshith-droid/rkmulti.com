"""Tests for M06 Search & Discovery — search_service."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m06_search.search_service import (
    SearchDocument,
    SearchFilters,
    SearchRequest,
    SearchService,
    SearchSort,
)


def make_service() -> SearchService:
    service = SearchService()
    service.index_many(
        [
            SearchDocument(
                "1",
                "Fresh Tomato",
                "Red ripe tomato per kg",
                category="veg",
                business_line="veg",
                price=Decimal("40.00"),
            ),
            SearchDocument(
                "2",
                "Potato Aloo",
                "Fresh aloo 1kg",
                category="veg",
                business_line="veg",
                price=Decimal("30.00"),
            ),
            SearchDocument(
                "3",
                "RO Water Can",
                "20 litre water can with returnable deposit",
                category="water",
                business_line="ro_water",
                price=Decimal("30.00"),
            ),
        ]
    )
    return service


def result_ids(response) -> list:
    return [r.document.document_id for r in response.results]


class SearchServiceTests(unittest.TestCase):
    def test_search_returns_matching_documents(self) -> None:
        service = make_service()
        response = service.search(SearchRequest("tomato"))
        self.assertIn("1", result_ids(response))
        self.assertGreaterEqual(response.total, 1)

    def test_telugu_query_matches_english_document(self) -> None:
        service = make_service()
        response = service.search(SearchRequest("టమోటా"))
        self.assertIn("1", result_ids(response))
        self.assertEqual(response.language, "telugu")

    def test_synonym_query_matches(self) -> None:
        service = make_service()
        response = service.search(SearchRequest("tamata"))
        self.assertIn("1", result_ids(response))

    def test_typo_is_corrected(self) -> None:
        service = make_service()
        response = service.search(SearchRequest("tomaato"))
        self.assertIn("1", result_ids(response))
        self.assertEqual(response.corrected_query, "tomato")

    def test_business_line_filter(self) -> None:
        service = make_service()
        response = service.search(
            SearchRequest(
                "water", filters=SearchFilters(business_line="ro_water")
            )
        )
        self.assertEqual(result_ids(response), ["3"])

    def test_price_filter(self) -> None:
        service = make_service()
        response = service.search(
            SearchRequest(
                "tomato", filters=SearchFilters(min_price=Decimal("50.00"))
            )
        )
        self.assertEqual(response.total, 0)

    def test_pagination(self) -> None:
        service = make_service()
        page1 = service.search(SearchRequest("fresh", page=1, page_size=1))
        page2 = service.search(SearchRequest("fresh", page=2, page_size=1))
        self.assertEqual(result_ids(page1), ["1"])
        self.assertEqual(result_ids(page2), ["2"])
        self.assertEqual(page1.total, 2)

    def test_sort_by_price_ascending(self) -> None:
        service = make_service()
        response = service.search(
            SearchRequest(
                "fresh", sort=SearchSort(field="price", descending=False)
            )
        )
        self.assertEqual(result_ids(response), ["2", "1"])

    def test_empty_query_returns_empty(self) -> None:
        service = make_service()
        response = service.search(SearchRequest(""))
        self.assertEqual(response.total, 0)
        self.assertEqual(response.results, [])

    def test_invalid_page_raises(self) -> None:
        service = make_service()
        with self.assertRaises(ValueError):
            service.search(SearchRequest("tomato", page=0))

    def test_remove_and_clear(self) -> None:
        service = make_service()
        self.assertTrue(service.remove("1"))
        self.assertEqual(service.document_count(), 2)
        service.clear()
        self.assertEqual(service.document_count(), 0)


if __name__ == "__main__":
    unittest.main()
