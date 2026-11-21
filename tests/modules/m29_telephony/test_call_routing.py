"""Tests for M29 Telephony Integration — call_routing."""

from __future__ import annotations

import unittest

from modules.m29_telephony.call_routing import CallRouting


class CallRoutingTests(unittest.TestCase):
    def test_route(self) -> None:
        routing = CallRouting()
        routing.set_route("sales", "extension_101")
        self.assertEqual(routing.route("sales"), "extension_101")
        self.assertIsNone(routing.route("billing"))

    def test_remove(self) -> None:
        routing = CallRouting()
        routing.set_route("sales", "ext1")
        self.assertTrue(routing.remove_route("sales"))
        self.assertFalse(routing.remove_route("sales"))


if __name__ == "__main__":
    unittest.main()
