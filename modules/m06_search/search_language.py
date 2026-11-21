"""M06 Search & Discovery — search_language.

Purpose
-------
Detects whether a query is Telugu, English (Latin), or mixed, and
provides deterministic Telugu <-> Latin transliteration so both scripts
resolve to the same normalised token.

Boundary
--------
* Pure text utilities. No search ranking, no persistence.
* Deterministic mapping (not an ML model).

Code → tests/modules/m06_search/test_search_language.py · 🔒 locked (M06).
"""

from __future__ import annotations

import re
from enum import Enum
from typing import Dict, List


class Language(str, Enum):
    TELUGU = "telugu"
    ENGLISH = "english"
    MIXED = "mixed"
    UNKNOWN = "unknown"


def _is_telugu_char(ch: str) -> bool:
    return 0x0C00 <= ord(ch) <= 0x0C7F


def has_telugu(text: str) -> bool:
    return any(_is_telugu_char(ch) for ch in text)


def has_latin(text: str) -> bool:
    return any("a" <= ch.lower() <= "z" for ch in text)


def detect_language(text: str) -> Language:
    telugu = has_telugu(text)
    latin = has_latin(text)
    if telugu and latin:
        return Language.MIXED
    if telugu:
        return Language.TELUGU
    if latin:
        return Language.ENGLISH
    return Language.UNKNOWN


def script_ratio(text: str) -> Dict[str, float]:
    """Fraction of Telugu vs Latin letters (ignoring digits/space/punct)."""
    letters = [ch for ch in text if ch.isalpha()]
    if not letters:
        return {"telugu": 0.0, "latin": 0.0}
    telugu = sum(1 for ch in letters if _is_telugu_char(ch))
    latin = len(letters) - telugu
    return {"telugu": telugu / len(letters), "latin": latin / len(letters)}


_VOWELS: Dict[str, str] = {
    "అ": "a", "ఆ": "aa", "ఇ": "i", "ఈ": "ii", "ఉ": "u", "ఊ": "uu",
    "ఋ": "ru", "ఎ": "e", "ఏ": "ee", "ఐ": "ai", "ఒ": "o", "ఓ": "oo",
    "ఔ": "au",
}

_CONSONANTS: Dict[str, str] = {
    "క": "k", "ఖ": "kh", "గ": "g", "ఘ": "gh", "ఙ": "ng",
    "చ": "ch", "ఛ": "chh", "జ": "j", "ఝ": "jh", "ఞ": "ny",
    "ట": "t", "ఠ": "th", "డ": "d", "ఢ": "dh", "ణ": "n",
    "త": "t", "థ": "th", "ద": "d", "ధ": "dh", "న": "n",
    "ప": "p", "ఫ": "ph", "బ": "b", "భ": "bh", "మ": "m",
    "య": "y", "ర": "r", "ల": "l", "వ": "v", "శ": "sh", "ష": "sh",
    "స": "s", "హ": "h", "ళ": "l", "ఱ": "r",
}

_MATRAS: Dict[str, str] = {
    "ా": "aa", "ి": "i", "ీ": "ii", "ు": "u", "ూ": "uu", "ృ": "ru",
    "ె": "e", "ే": "ee", "ై": "ai", "ొ": "o", "ో": "oo", "ౌ": "au",
}

_POST_VOWEL: Dict[str, str] = {"ం": "m", "ః": "h", "ఁ": "n"}

_VOWEL_SIGNS: Dict[str, str] = {**_MATRAS, **_POST_VOWEL}
_VIRAMA = "్"


def transliterate_telugu_to_latin(text: str) -> str:
    """Deterministic Telugu -> Latin (ITRANS-like) romanisation."""
    out: List[str] = []
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        if ch in _CONSONANTS:
            base = _CONSONANTS[ch]
            i += 1
            if i < n and text[i] == _VIRAMA:
                out.append(base)
                i += 1
            elif i < n and text[i] in _VOWEL_SIGNS:
                out.append(base + _VOWEL_SIGNS[text[i]])
                i += 1
            else:
                out.append(base + "a")
        elif ch in _VOWELS:
            out.append(_VOWELS[ch])
            i += 1
            if i < n and text[i] in _POST_VOWEL:
                out.append(_POST_VOWEL[text[i]])
                i += 1
        elif ch in _VOWEL_SIGNS or ch == _VIRAMA:
            i += 1  # stray sign without a consonant/vowel base
        else:
            out.append(ch)
            i += 1
    return "".join(out)


_ROMAN_TO_TELUGU_KEYWORDS: Dict[str, str] = {
    "tomato": "టమోటా",
    "brinjal": "వంకాయ",
    "onion": "ఉల్లిపాయ",
    "potato": "బంగాళాదుంప",
    "chilli": "మిరపకాయ",
    "coriander": "కొత్తిమీర",
    "water": "నీళ్ళు",
    "milk": "పాలు",
    "rice": "బియ్యం",
    "sugar": "చక్కెర",
}


def transliterate_latin_to_telugu(text: str) -> str:
    """Best-effort Latin -> Telugu via a curated keyword map."""
    return " ".join(
        _ROMAN_TO_TELUGU_KEYWORDS.get(w, w) for w in text.strip().lower().split()
    )


class SearchLanguage:
    """Language helpers used by the search pipeline."""

    def detect(self, text: str) -> Language:
        return detect_language(text)

    def normalize(self, text: str) -> str:
        """Lowercase, romanise Telugu, and collapse to alphanumeric tokens."""
        out = transliterate_telugu_to_latin(text.strip().lower())
        out = re.sub(r"[^a-z0-9]+", " ", out)
        return " ".join(out.split())

    def transliterate_to_latin(self, text: str) -> str:
        return transliterate_telugu_to_latin(text)

    def transliterate_to_telugu(self, text: str) -> str:
        return transliterate_latin_to_telugu(text)
