"""M01 Core Kernel — config_loader.

Purpose
-------
Loads configuration from dicts, environment variables, or JSON files and
exposes typed accessors with defaults and nested (dotted) keys.

Boundary
--------
* Pure configuration. No business logic.

Code → tests/core/test_config_loader.py · 🔒 locked (M01).
"""

from __future__ import annotations

import json
import os
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional


class ConfigError(ValueError):
    def __init__(self, code: str, message: str) -> None:
        self.code = code
        self.message = message
        super().__init__(f"{code}: {message}")


class Config:
    def __init__(self, data: Dict[str, Any], *, source: str = "dict") -> None:
        self._data = dict(data or {})
        self.source = source

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Config":
        return cls(data, source="dict")

    @classmethod
    def from_env(cls, prefix: str = "") -> "Config":
        data = {}
        for key, value in os.environ.items():
            if prefix and not key.startswith(prefix):
                continue
            data[key[len(prefix):]] = value
        return cls(data, source="env")

    @classmethod
    def from_json_file(cls, path: str) -> "Config":
        try:
            with open(path, "r", encoding="utf-8") as fh:
                data = json.load(fh)
        except FileNotFoundError as exc:
            raise ConfigError("CFG-0001", f"config file not found: {path}") from exc
        except json.JSONDecodeError as exc:
            raise ConfigError("CFG-0002", f"invalid JSON in {path}") from exc
        if not isinstance(data, dict):
            raise ConfigError("CFG-0003", "config root must be a JSON object")
        return cls(data, source=path)

    def _lookup(self, key: str) -> Any:
        node: Any = self._data
        for part in key.split("."):
            if not isinstance(node, dict) or part not in node:
                raise KeyError(key)
            node = node[part]
        return node

    def get(self, key: str, default: Any = None) -> Any:
        try:
            return self._lookup(key)
        except KeyError:
            return default

    def get_required(self, key: str) -> Any:
        try:
            return self._lookup(key)
        except KeyError:
            raise ConfigError("CFG-0004", f"missing required config key {key!r}") from None

    def get_str(self, key: str, default: Optional[str] = None) -> Optional[str]:
        value = self.get(key, default)
        return str(value) if value is not None else None

    def get_int(self, key: str, default: Optional[int] = None) -> Optional[int]:
        value = self.get(key, default)
        if value is None:
            return None
        try:
            return int(value)
        except (TypeError, ValueError):
            raise ConfigError("CFG-0005", f"config key {key!r} is not an int") from None

    def get_bool(self, key: str, default: Optional[bool] = None) -> Optional[bool]:
        value = self.get(key, default)
        if value is None:
            return None
        if isinstance(value, bool):
            return value
        if isinstance(value, str):
            lowered = value.strip().lower()
            if lowered in ("true", "1", "yes", "on"):
                return True
            if lowered in ("false", "0", "no", "off"):
                return False
        raise ConfigError("CFG-0006", f"config key {key!r} is not a bool")

    def get_decimal(self, key: str, default: Optional[Decimal] = None) -> Optional[Decimal]:
        value = self.get(key, default)
        if value is None:
            return None
        try:
            return Decimal(str(value))
        except InvalidOperation:
            raise ConfigError("CFG-0007", f"config key {key!r} is not a number") from None

    def get_list(self, key: str, default: Optional[List[Any]] = None) -> List[Any]:
        value = self.get(key, default)
        if value is None:
            return []
        if not isinstance(value, list):
            raise ConfigError("CFG-0008", f"config key {key!r} is not a list")
        return value

    def to_dict(self) -> Dict[str, Any]:
        return dict(self._data)

    def __contains__(self, key: str) -> bool:
        try:
            self._lookup(key)
            return True
        except KeyError:
            return False
