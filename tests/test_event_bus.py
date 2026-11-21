"""Tests for M01 Core Kernel — event_bus."""

from __future__ import annotations

import unittest

from core.event_bus import Event, EventBus, EventBusError


class EventBusTests(unittest.TestCase):
    def test_publish_delivers_to_subscriber(self) -> None:
        bus = EventBus()
        received: list = []
        bus.subscribe("order.created", lambda e: received.append(e))
        bus.publish("order.created", {"order_id": "1"}, request_id="req-1")
        self.assertEqual(len(received), 1)
        self.assertIsInstance(received[0], Event)
        self.assertEqual(received[0].payload["order_id"], "1")
        self.assertEqual(received[0].request_id, "req-1")

    def test_multiple_subscribers_all_called(self) -> None:
        bus = EventBus()
        calls: list = []
        bus.subscribe("x", lambda e: calls.append("a"))
        bus.subscribe("x", lambda e: calls.append("b"))
        bus.publish("x")
        self.assertEqual(calls, ["a", "b"])

    def test_events_without_subscribers_are_still_recorded(self) -> None:
        bus = EventBus()
        bus.publish("no.listeners", {"k": "v"})
        self.assertEqual(len(bus), 1)

    def test_unsubscribe_stops_delivery(self) -> None:
        bus = EventBus()
        calls: list = []

        def handler(event: Event) -> None:
            calls.append(event)

        bus.subscribe("x", handler)
        self.assertTrue(bus.unsubscribe("x", handler))
        bus.publish("x")
        self.assertEqual(calls, [])
        self.assertFalse(bus.unsubscribe("x", handler))

    def test_publish_isolates_handler_failure(self) -> None:
        bus = EventBus()
        ok: list = []

        def bad(event: Event) -> None:
            raise RuntimeError("boom")

        bus.subscribe("x", bad)
        bus.subscribe("x", lambda e: ok.append(e))
        bus.publish("x")
        self.assertEqual(len(ok), 1)
        record = bus.history()[0]
        self.assertTrue(record.errors)

    def test_invalid_event_type_raises(self) -> None:
        bus = EventBus()
        with self.assertRaises(EventBusError):
            bus.publish("   ")
        with self.assertRaises(EventBusError):
            bus.subscribe("", lambda e: None)

    def test_duplicate_subscribe_raises(self) -> None:
        bus = EventBus()

        def handler(event: Event) -> None:
            pass

        bus.subscribe("x", handler)
        with self.assertRaises(EventBusError):
            bus.subscribe("x", handler)

    def test_history_is_bounded(self) -> None:
        bus = EventBus(max_history=3)
        for i in range(5):
            bus.publish("e", {"i": i})
        self.assertEqual(len(bus), 3)
        self.assertEqual(bus.history()[0].event.payload["i"], 2)

    def test_history_filter_by_type(self) -> None:
        bus = EventBus()
        bus.publish("a")
        bus.publish("b")
        bus.publish("a")
        self.assertEqual(len(bus.history("a")), 2)
        self.assertEqual(len(bus.history("b")), 1)

    def test_listener_count(self) -> None:
        bus = EventBus()
        bus.subscribe("a", lambda e: None)
        bus.subscribe("a", lambda e: None)
        bus.subscribe("b", lambda e: None)
        self.assertEqual(bus.listener_count("a"), 2)
        self.assertEqual(bus.listener_count(), 3)
        self.assertTrue(bus.has_subscribers("a"))


if __name__ == "__main__":
    unittest.main()
