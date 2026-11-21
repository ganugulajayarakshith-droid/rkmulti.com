"""Tests for M01 Core Kernel — exception_handler."""

from __future__ import annotations

import unittest

from core.exception_handler import ExceptionHandler


class CustomError(Exception):
    pass


def _boom():
    raise ValueError("x")


class ExceptionHandlerTests(unittest.TestCase):
    def test_code_for_mapped(self) -> None:
        handler = ExceptionHandler().map(CustomError, "CUSTOM-1")
        self.assertEqual(handler.code_for(CustomError()), "CUSTOM-1")

    def test_safe_call_ok(self) -> None:
        handler = ExceptionHandler()
        result = handler.safe_call(lambda: 42)
        self.assertTrue(result.ok)
        self.assertEqual(result.value, 42)

    def test_safe_call_error(self) -> None:
        handler = ExceptionHandler().map(ValueError, "VAL-1")
        result = handler.safe_call(_boom)
        self.assertFalse(result.ok)
        self.assertEqual(result.error_code, "VAL-1")
        self.assertIsInstance(result.exception, ValueError)

    def test_retry_succeeds_eventually(self) -> None:
        handler = ExceptionHandler()
        calls: list = []

        def flaky():
            calls.append(1)
            if len(calls) < 3:
                raise ValueError("x")
            return "ok"

        result = handler.retry(flaky, retries=3, backoff=0)
        self.assertTrue(result.ok)
        self.assertEqual(result.value, "ok")
        self.assertEqual(len(calls), 3)

    def test_retry_exhausts(self) -> None:
        handler = ExceptionHandler()
        result = handler.retry(_boom, retries=2, backoff=0)
        self.assertFalse(result.ok)
        self.assertIsInstance(result.exception, ValueError)


if __name__ == "__main__":
    unittest.main()
