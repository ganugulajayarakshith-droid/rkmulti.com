"""Tests for M54 Copilot — query_interpreter."""

from __future__ import annotations

import unittest

from modules.m54_copilot.query_interpreter import QueryInterpreter


class QueryInterpreterTests(unittest.TestCase):
    def test_interpret(self) -> None:
        result = QueryInterpreter().interpret("veg sales yesterday")
        self.assertEqual(result["intent"], "sales")
        self.assertEqual(result["business_line"], "veg")

    def test_unknown_intent(self) -> None:
        result = QueryInterpreter().interpret("what is the weather")
        self.assertEqual(result["intent"], "unknown")

    def test_empty_query_raises(self) -> None:
        with self.assertRaises(ValueError):
            QueryInterpreter().interpret(" ")


if __name__ == "__main__":
    unittest.main()
