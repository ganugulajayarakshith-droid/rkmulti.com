"""Tests for M01 Core Kernel — logger."""

from __future__ import annotations

import logging
import unittest

from core.logger import Logger


class _ListHandler(logging.Handler):
    def __init__(self) -> None:
        super().__init__()
        self.records: list = []

    def emit(self, record: logging.LogRecord) -> None:
        self.records.append(record)


class LoggerTests(unittest.TestCase):
    def test_logs_structured_fields(self) -> None:
        handler = _ListHandler()
        logger = Logger("test", level="info", handler=handler)
        logger.info("order created", request_id="r1")
        self.assertEqual(len(handler.records), 1)
        self.assertIn("request_id='r1'", handler.records[0].getMessage())

    def test_level_filtering(self) -> None:
        handler = _ListHandler()
        logger = Logger("test", level="info", handler=handler)
        logger.debug("hidden")
        self.assertEqual(len(handler.records), 0)

    def test_error_level(self) -> None:
        handler = _ListHandler()
        logger = Logger("test", level="info", handler=handler)
        logger.error("boom", code="X-1")
        self.assertEqual(handler.records[0].levelno, logging.ERROR)

    def test_set_level(self) -> None:
        handler = _ListHandler()
        logger = Logger("test", level="warning", handler=handler)
        logger.info("hidden")
        self.assertEqual(len(handler.records), 0)
        logger.set_level("info")
        logger.info("shown")
        self.assertEqual(len(handler.records), 1)


if __name__ == "__main__":
    unittest.main()
