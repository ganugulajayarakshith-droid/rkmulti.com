"""M28 Intent & Entity — request_parser.

Purpose
-------
Parses text into intent + entities via detector and extractor.

Boundary
--------
* NLU orchestration.

Code → tests/modules/m28_intent/test_request_parser.py · 🔒 locked (M28).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, Optional

from modules.m28_intent.entity_extractor import EntityExtractor
from modules.m28_intent.intent_detector import IntentDetector
from modules.m28_intent.language_normalizer import LanguageNormalizer


@dataclass
class ParsedRequest:
    text: str
    intent: Optional[str] = None
    entities: Dict[str, Any] = field(default_factory=dict)
    normalized: str = ""


class RequestParser:
    def __init__(self, intent_detector: IntentDetector = None, entity_extractor: EntityExtractor = None) -> None:
        self.intent_detector = intent_detector or IntentDetector()
        self.entity_extractor = entity_extractor or EntityExtractor()
        self.normalizer = LanguageNormalizer()

    def parse(self, text: str) -> ParsedRequest:
        normalized = self.normalizer.normalize(text)
        intent = self.intent_detector.detect(text)
        entities = self.entity_extractor.extract(text)
        return ParsedRequest(text=text.strip(), intent=intent, entities=entities, normalized=normalized)
