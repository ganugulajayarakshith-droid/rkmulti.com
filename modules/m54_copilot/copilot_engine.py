"""M54 Copilot — copilot_engine.

Purpose
-------
Orchestrates a copilot query: interpret intent, summarize metrics, and narrate
a response.

Boundary
--------
* Orchestration only. Interpretation/summary/narration live in their own files.

Code → tests/modules/m54_copilot/test_copilot_engine.py · 🔒 locked (M54).
"""

from __future__ import annotations

from typing import Any, Dict, Optional

from modules.m54_copilot.insight_generator import InsightGenerator
from modules.m54_copilot.query_interpreter import QueryInterpreter
from modules.m54_copilot.report_narrator import ReportNarrator


class CopilotEngine:
    """End-to-end copilot query pipeline."""

    def __init__(
        self,
        *,
        interpreter: Optional[QueryInterpreter] = None,
        insight: Optional[InsightGenerator] = None,
        narrator: Optional[ReportNarrator] = None,
    ) -> None:
        self.interpreter = interpreter or QueryInterpreter()
        self.insight = insight or InsightGenerator()
        self.narrator = narrator or ReportNarrator()

    def ask(self, query: str, metrics: Optional[Dict[str, object]] = None) -> Dict[str, Any]:
        interpretation = self.interpreter.interpret(query)
        result: Dict[str, Any] = {"interpretation": interpretation}
        if metrics:
            summary = self.insight.generate(metrics)
            result["summary"] = summary
            result["narrative"] = self.narrator.narrate(query, summary)
        return result
