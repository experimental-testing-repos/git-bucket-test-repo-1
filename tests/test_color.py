"""Unit tests for ANSI color mode."""

import unittest
from orbit.color import BLUE, GREEN, RED, colorize_temp


class TestColorMode(unittest.TestCase):
    def test_disabled_returns_plain(self) -> None:
        self.assertEqual(colorize_temp(20.0, "20.0°C", enabled=False), "20.0°C")

    def test_temperature_bands(self) -> None:
        self.assertIn(BLUE, colorize_temp(2.0, "2.0°C"))
        self.assertIn(GREEN, colorize_temp(18.0, "18.0°C"))
        self.assertIn(RED, colorize_temp(30.0, "30.0°C"))


if __name__ == "__main__":
    unittest.main()
