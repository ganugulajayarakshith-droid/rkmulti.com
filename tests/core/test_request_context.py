"""Tests for M01 Core Kernel — request_context."""

from __future__ import annotations

import unittest

from core.request_context import RequestContext, request_scope


class RequestContextTests(unittest.TestCase):
    def tearDown(self) -> None:
        RequestContext.clear()

    def test_defaults_none(self) -> None:
        self.assertIsNone(RequestContext.get_request_id())

    def test_set_and_get(self) -> None:
        RequestContext.set(request_id="r1", user_id="u1", business_line="veg")
        self.assertEqual(RequestContext.get_request_id(), "r1")
        self.assertEqual(RequestContext.get_user_id(), "u1")
        self.assertEqual(RequestContext.get_business_line(), "veg")

    def test_snapshot(self) -> None:
        RequestContext.set(request_id="r1")
        self.assertEqual(RequestContext.snapshot()["request_id"], "r1")

    def test_request_scope_resets(self) -> None:
        with request_scope(request_id="r1", business_line="veg") as ctx:
            self.assertEqual(ctx["business_line"], "veg")
            self.assertEqual(RequestContext.get_request_id(), "r1")
        self.assertIsNone(RequestContext.get_request_id())

    def test_clear(self) -> None:
        RequestContext.set(request_id="r1")
        RequestContext.clear()
        self.assertIsNone(RequestContext.get_request_id())


if __name__ == "__main__":
    unittest.main()
