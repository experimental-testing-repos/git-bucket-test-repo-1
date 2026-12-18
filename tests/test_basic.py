"""Basic unit tests for Orbit Weather CLI."""

import unittest
from orbit.units import celsius_to_fahrenheit, fahrenheit_to_celsius
from orbit.cache import ObservationCache
from orbit.formatter import format_report


class TestBasic(unittest.TestCase):
    def test_unit_roundtrip(self) -> None:
        self.assertAlmostEqual(fahrenheit_to_celsius(celsius_to_fahrenheit(20.0)), 20.0)

    def test_cache_set_get(self) -> None:
        cache = ObservationCache()
        cache.set("solaria", {"temp": 21.5})
        self.assertEqual(cache.get("solaria"), {"temp": 21.5})

    def test_format_report(self) -> None:
        out = format_report({"city": "Solaria", "temp": 21.5, "condition": "Clear", "humidity": 50})
        self.assertIn("Solaria", out)
        self.assertIn("21.5°C", out)


if __name__ == "__main__":
    unittest.main()
