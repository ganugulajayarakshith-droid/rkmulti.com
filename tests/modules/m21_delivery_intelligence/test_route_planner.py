"""Tests for M21 Delivery Intelligence — route_planner."""

from __future__ import annotations

import unittest

from modules.m21_delivery_intelligence.route_planner import RoutePlanner


class RoutePlannerTests(unittest.TestCase):
    def test_plan_nearest_neighbour(self) -> None:
        planner = RoutePlanner()
        planner.add_stop("a", 1, 1)
        planner.add_stop("b", 10, 10)
        planner.add_stop("c", 2, 2)
        route = planner.plan()
        self.assertEqual(route[0], "a")  # nearest to origin
        self.assertEqual(len(route), 3)

    def test_total_distance(self) -> None:
        planner = RoutePlanner()
        planner.add_stop("a", 3, 4)
        self.assertEqual(planner.total_distance(), 5.0)

    def test_empty_id_raises(self) -> None:
        with self.assertRaises(ValueError):
            RoutePlanner().add_stop("  ", 1, 1)


if __name__ == "__main__":
    unittest.main()
