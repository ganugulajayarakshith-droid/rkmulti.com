"""M01 Core Kernel — logger.

Purpose
-------
Structured logging with request_id and arbitrary key/value fields,
wrapping the standard library ``logging`` module.

Boundary
--------
* Log emission only. No business logic.

Code → tests/core/test_logger.py · 🔒 locked (M01).
"""

from __future__ import annotations

import logging
from typing import Any, Dict, Optional


_LEVELS = {
    "debug": logging.DEBUG,
    "info": logging.INFO,
    "warning": logging.WARNING,
    "warn": logging.WARNING,
    "error": logging.ERROR,
    "critical": logging.CRITICAL,
}


class Logger:
    def __init__(
        self,
        name: str = "commerce_platform",
        level: str = "info",
        handler: Optional[logging.Handler] = None,
    ) -> None:
        self._logger = logging.getLogger(name)
        self._logger.setLevel(_LEVELS.get(level, logging.INFO))
        self._logger.propagate = False
        if handler is not None:
            self._logger.handlers = [handler]
        elif not self._logger.handlers:
            stream = logging.StreamHandler()
            stream.setFormatter(
                logging.Formatter("%(asctime)s %(levelname)s %(message)s")
            )
            self._logger.addHandler(stream)

    def _emit(self, level: int, message: str, **fields: Any) -> None:
        parts = [message]
        parts.extend(f"{key}={value!r}" for key, value in fields.items())
        self._logger.log(level, " ".join(parts))

    def log(self, level: str, message: str, **fields: Any) -> None:
        self._emit(_LEVELS.get(level, logging.INFO), message, **fields)

    def debug(self, message: str, **fields: Any) -> None:
        self._emit(logging.DEBUG, message, **fields)

    def info(self, message: str, **fields: Any) -> None:
        self._emit(logging.INFO, message, **fields)

    def warning(self, message: str, **fields: Any) -> None:
        self._emit(logging.WARNING, message, **fields)

    def error(self, message: str, **fields: Any) -> None:
        self._emit(logging.ERROR, message, **fields)

    def critical(self, message: str, **fields: Any) -> None:
        self._emit(logging.CRITICAL, message, **fields)

    def set_level(self, level: str) -> None:
        self._logger.setLevel(_LEVELS.get(level, logging.INFO))

    def child(self, name: str) -> "Logger":
        return Logger(f"{self._logger.name}.{name}", handler=self._logger.handlers[0] if self._logger.handlers else None)

    def __repr__(self) -> str:
        return f"Logger({self._logger.name!r})"
