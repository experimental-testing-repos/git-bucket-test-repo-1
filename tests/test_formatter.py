"""Unit tests for orbit.formatter."""

import unittest
from orbit.formatter import format_report


class TestFormatter(unittest.TestCase):
    def test_negative_temperature(self) -> None:
        out = format_report({"city": "Aethelgard", "temp": -3.4, "condition": "Snow", "humidity": 68})
        self.assertEqual(out, "Aethelgard: -3.4°C (Snow, 68% humidity)")

    def test_missing_humidity(self) -> None:
        out = format_report({"city": "Mirella", "temp": 28.9, "condition": "Sunny"})
        self.assertEqual(out, "Mirella: 28.9°C (Sunny)")


if __name__ == "__main__":
    unittest.main()
