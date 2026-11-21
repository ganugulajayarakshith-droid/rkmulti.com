"""M40 Tax — tax_rule_version.

Purpose
-------
Versioned tax rules with effective dates, so historical and current rates can
be resolved deterministically.

Boundary
--------
* Rule version data + lookup only.

Code → tests/modules/m40_tax_compliance/test_tax_rule_version.py · 🔒 locked (M40).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional


class TaxRuleVersion:
    """One versioned tax rule."""

    def __init__(
        self,
        name: str,
        version: str,
        effective_from: dt.date,
        rate: object,
        *,
        description: str = "",
        rule_id: Optional[str] = None,
    ) -> None:
        if not name.strip():
            raise ValueError("TRV-0001: name cannot be empty")
        if not version.strip():
            raise ValueError("TRV-0002: version cannot be empty")
        rate_dec = self._dec(rate)
        if rate_dec < 0:
            raise ValueError("TRV-0003: rate cannot be negative")
        self.rule_id = rule_id or uuid.uuid4().hex
        self.name = name.strip()
        self.version = version.strip()
        self.effective_from = effective_from
        self.rate = rate_dec
        self.description = description

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"TRV-0004: invalid decimal {value!r}") from exc

    def is_effective(self, on: Optional[dt.date] = None) -> bool:
        return (on or dt.date.today()) >= self.effective_from

    def to_dict(self) -> Dict[str, Any]:
        return {
            "rule_id": self.rule_id,
            "name": self.name,
            "version": self.version,
            "effective_from": self.effective_from.isoformat(),
            "rate": str(self.rate),
            "description": self.description,
        }


class TaxRuleCatalog:
    """Stores and resolves versioned tax rules."""

    def __init__(self) -> None:
        self._rules: Dict[str, List[TaxRuleVersion]] = {}

    def add_version(self, rule: TaxRuleVersion) -> TaxRuleVersion:
        if not isinstance(rule, TaxRuleVersion):
            raise TypeError("TRV-0005: expected TaxRuleVersion")
        self._rules.setdefault(rule.name, []).append(rule)
        self._rules[rule.name].sort(key=lambda r: r.effective_from)
        return rule

    def get(self, name: str, version: Optional[str] = None) -> Optional[TaxRuleVersion]:
        versions = self._rules.get(name, [])
        if version is None:
            return versions[-1] if versions else None
        for rule in versions:
            if rule.version == version:
                return rule
        return None

    def current(self, name: str, on: Optional[dt.date] = None) -> Optional[TaxRuleVersion]:
        effective = [r for r in self._rules.get(name, []) if r.is_effective(on)]
        return effective[-1] if effective else None

    def to_dict(self) -> Dict[str, Any]:
        return {name: [r.to_dict() for r in rules] for name, rules in self._rules.items()}

    def __len__(self) -> int:
        return sum(len(rules) for rules in self._rules.values())
