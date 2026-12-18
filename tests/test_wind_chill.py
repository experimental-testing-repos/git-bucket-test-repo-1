"""Unit tests for wind chill calculation."""

import unittest
from orbit.wind_chill import calculate_wind_chill_c


class TestWindChill(unittest.TestCase):
    def test_warm_temperature_unchanged(self) -> None:
        self.assertEqual(calculate_wind_chill_c(18.0, 20.0), 18.0)

    def test_cold_windy_temperature(self) -> None:
        self.assertLess(calculate_wind_chill_c(0.0, 20.0), 0.0)


if __name__ == "__main__":
    unittest.main()
