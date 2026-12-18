"""Unit tests for orbit.units."""

import unittest
from orbit.units import celsius_to_fahrenheit, fahrenheit_to_celsius, kph_to_mph


class TestUnits(unittest.TestCase):
    def test_freezing_point(self) -> None:
        self.assertEqual(celsius_to_fahrenheit(0.0), 32.0)
        self.assertEqual(fahrenheit_to_celsius(32.0), 0.0)

    def test_negative_wind_raises(self) -> None:
        with self.assertRaises(ValueError):
            kph_to_mph(-5.0)


if __name__ == "__main__":
    unittest.main()
