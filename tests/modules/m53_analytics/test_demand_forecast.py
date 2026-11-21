"""Tests for M53 Analytics — demand_forecast."""

from __future__ import annotations

import unittest

from modules.m53_analytics.demand_forecast import DemandForecast


class DemandForecastTests(unittest.TestCase):
    def test_moving_average(self) -> None:
        forecast = DemandForecast(window=2)
        forecast.record("10")
        forecast.record("20")
        forecast.record("30")
        self.assertEqual(forecast.forecast(), 25)

    def test_empty_returns_zero(self) -> None:
        self.assertEqual(DemandForecast().forecast(), 0)

    def test_negative_demand_raises(self) -> None:
        with self.assertRaises(ValueError):
            DemandForecast().record("-1")


if __name__ == "__main__":
    unittest.main()
