"""M02 Business Management — business_settings.

Purpose
-------
Configurable business settings (currency, timezone, language, invoice
prefix, default business line) plus an extensible key/value store.

Boundary
--------
* Settings data + validation. No business logic.

Code → tests/modules/m02_business/test_business_settings.py · 🔒 locked (M02).
"""

from __future__ import annotations

from typing import Any, Dict, Mapping, Optional

from modules.m02_business.business_line import BusinessLine


class BusinessSettings:
    def __init__(
        self,
        *,
        currency: str = "INR",
        timezone: str = "Asia/Kolkata",
        language: str = "en",
        date_format: str = "%Y-%m-%d",
        invoice_prefix: str = "INV",
        default_business_line: Optional[str] = None,
        settings: Optional[Mapping[str, Any]] = None,
    ) -> None:
        currency = currency.strip().upper()
        if len(currency) != 3:
            raise ValueError("BS-0001: currency must be a 3-letter code")
        if not timezone.strip():
            raise ValueError("BS-0002: timezone cannot be empty")
        if default_business_line is not None:
            default_business_line = BusinessLine.parse(default_business_line).value
        self.currency = currency
        self.timezone = timezone.strip()
        self.language = language
        self.date_format = date_format
        self.invoice_prefix = invoice_prefix
        self.default_business_line = default_business_line
        self._settings: Dict[str, Any] = dict(settings or {})

    def get(self, key: str, default: Any = None) -> Any:
        return self._settings.get(key, default)

    def get_required(self, key: str) -> Any:
        if key not in self._settings:
            raise KeyError(f"BS-0003: missing setting {key!r}")
        return self._settings[key]

    def set(self, key: str, value: Any) -> None:
        self._settings[key] = value

    def update(self, mapping: Mapping[str, Any]) -> None:
        self._settings.update(mapping)

    def delete(self, key: str) -> bool:
        return self._settings.pop(key, None) is not None

    def to_dict(self) -> Dict[str, Any]:
        data = {
            "currency": self.currency,
            "timezone": self.timezone,
            "language": self.language,
            "date_format": self.date_format,
            "invoice_prefix": self.invoice_prefix,
            "default_business_line": self.default_business_line,
        }
        data.update(self._settings)
        return data

    def __contains__(self, key: str) -> bool:
        return key in self._settings
