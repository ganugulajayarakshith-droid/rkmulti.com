"""Tests for M06 Search & Discovery — synonym_map."""

from __future__ import annotations

import unittest

from modules.m06_search.synonym_map import SynonymMap


class SynonymMapTests(unittest.TestCase):
    def test_add_group_and_canonicalize(self) -> None:
        m = SynonymMap()
        m.add_group(["tomato", "tamata", "తమాట"], canonical="tomato")
        self.assertEqual(m.canonicalize("tamata"), "tomato")
        self.assertEqual(m.canonicalize("తమాట"), "tomato")

    def test_expand_returns_entire_group(self) -> None:
        m = SynonymMap()
        m.add_group(["a", "b", "c"], canonical="a")
        self.assertEqual(m.expand("b"), {"a", "b", "c"})

    def test_case_insensitive_by_default(self) -> None:
        m = SynonymMap()
        m.add_synonym("Tomato", "TAMATA")
        self.assertEqual(m.canonicalize("tamata"), "tomato")

    def test_unknown_term_returns_default(self) -> None:
        m = SynonymMap()
        self.assertIsNone(m.canonicalize("zzz"))
        self.assertEqual(m.canonicalize("zzz", "fallback"), "fallback")

    def test_merging_overlapping_groups(self) -> None:
        m = SynonymMap()
        m.add_group(["a", "b"], canonical="a")
        m.add_group(["b", "c"], canonical="b")  # overlaps -> merge
        self.assertIn("c", m.expand("a"))
        self.assertEqual(m.canonicalize("c"), "b")

    def test_add_synonym_to_existing_group(self) -> None:
        m = SynonymMap()
        m.add_group(["tomato", "tamata"], canonical="tomato")
        m.add_synonym("tomato", "tamato")
        self.assertIn("tamato", m.expand("tomato"))

    def test_remove_term(self) -> None:
        m = SynonymMap()
        m.add_group(["a", "b"])
        self.assertTrue(m.remove_term("b"))
        self.assertNotIn("b", m.expand("a"))
        self.assertFalse(m.remove_term("b"))

    def test_default_synonyms_are_seeded(self) -> None:
        m = SynonymMap.with_defaults()
        self.assertEqual(m.canonicalize("vankaya"), "brinjal")
        self.assertEqual(m.canonicalize("వంకాయ"), "brinjal")
        self.assertEqual(m.canonicalize("ullipaya"), "onion")

    def test_contains_and_len(self) -> None:
        m = SynonymMap()
        m.add_group(["a", "b"])
        m.add_group(["c", "d"])
        self.assertIn("a", m)
        self.assertNotIn("z", m)
        self.assertEqual(len(m), 2)

    def test_to_dict(self) -> None:
        m = SynonymMap()
        m.add_group(["tomato", "tamata"], canonical="tomato")
        self.assertEqual(m.to_dict()["tomato"], ["tamata", "tomato"])


if __name__ == "__main__":
    unittest.main()
