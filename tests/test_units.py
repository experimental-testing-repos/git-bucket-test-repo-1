"""Unit tests for orbit.units."""

import unittest
from orbit.units import (
    celsius_to_fahrenheit,
    celsius_to_kelvin,
    fahrenheit_to_celsius,
    kelvin_to_celsius,
    kph_to_mph,
)


class TestUnits(unittest.TestCase):
    def test_freezing_point(self) -> None:
        self.assertEqual(celsius_to_fahrenheit(0.0), 32.0)
        self.assertEqual(fahrenheit_to_celsius(32.0), 0.0)

    def test_kelvin_conversion(self) -> None:
        self.assertEqual(celsius_to_kelvin(0.0), 273.15)
        self.assertEqual(kelvin_to_celsius(273.15), 0.0)

    def test_below_absolute_zero_raises(self) -> None:
        with self.assertRaises(ValueError):
            celsius_to_kelvin(-300.0)

    def test_negative_wind_raises(self) -> None:
        with self.assertRaises(ValueError):
            kph_to_mph(-5.0)


if __name__ == "__main__":
    unittest.main()
