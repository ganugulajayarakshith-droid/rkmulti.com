"""Tests for M06 Search & Discovery — search_language."""

from __future__ import annotations

import unittest

from modules.m06_search.search_language import (
    Language,
    SearchLanguage,
    detect_language,
    has_telugu,
    script_ratio,
    transliterate_latin_to_telugu,
    transliterate_telugu_to_latin,
)


class DetectLanguageTests(unittest.TestCase):
    def test_english(self) -> None:
        self.assertEqual(detect_language("tomato"), Language.ENGLISH)

    def test_telugu(self) -> None:
        self.assertEqual(detect_language("టమోటా"), Language.TELUGU)

    def test_mixed(self) -> None:
        self.assertEqual(detect_language("2 కేజీ tomato"), Language.MIXED)

    def test_unknown(self) -> None:
        self.assertEqual(detect_language("12345"), Language.UNKNOWN)

    def test_has_telugu(self) -> None:
        self.assertTrue(has_telugu("టమోటా"))
        self.assertFalse(has_telugu("tomato"))

    def test_script_ratio(self) -> None:
        self.assertEqual(script_ratio("abcట")["telugu"], 0.25)
        self.assertEqual(script_ratio("abcట")["latin"], 0.75)


class TransliterationTests(unittest.TestCase):
    def test_independent_vowels(self) -> None:
        self.assertEqual(transliterate_telugu_to_latin("అ"), "a")
        self.assertEqual(transliterate_telugu_to_latin("ఆ"), "aa")

    def test_consonant_inherent_a(self) -> None:
        self.assertEqual(transliterate_telugu_to_latin("క"), "ka")

    def test_vowel_sign(self) -> None:
        self.assertEqual(transliterate_telugu_to_latin("కి"), "ki")

    def test_virama_removes_vowel(self) -> None:
        self.assertEqual(transliterate_telugu_to_latin("క్"), "k")

    def test_anusvara(self) -> None:
        self.assertEqual(transliterate_telugu_to_latin("అం"), "am")

    def test_full_word(self) -> None:
        self.assertEqual(transliterate_telugu_to_latin("రామ"), "raama")

    def test_latin_to_telugu_keyword(self) -> None:
        self.assertEqual(transliterate_latin_to_telugu("tomato"), "టమోటా")

    def test_latin_to_telugu_unknown_passthrough(self) -> None:
        self.assertEqual(transliterate_latin_to_telugu("unknownxyz"), "unknownxyz")


class SearchLanguageTests(unittest.TestCase):
    def test_normalize_lowercases_and_strips(self) -> None:
        self.assertEqual(SearchLanguage().normalize("  Tomato!  "), "tomato")

    def test_normalize_romanises_telugu(self) -> None:
        self.assertEqual(SearchLanguage().normalize("అం"), "am")

    def test_detect_delegates(self) -> None:
        self.assertEqual(SearchLanguage().detect("టమోటా"), Language.TELUGU)


if __name__ == "__main__":
    unittest.main()
