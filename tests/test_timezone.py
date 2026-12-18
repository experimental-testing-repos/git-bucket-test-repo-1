"""Unit tests for timezone offset formatting."""

import unittest
from datetime import datetime, timezone
from orbit.timezone import format_timestamp_with_offset


class TestTimezone(unittest.TestCase):
    def test_offset_conversion(self) -> None:
        dt = datetime(2025, 6, 15, 12, 0, tzinfo=timezone.utc)
        self.assertEqual(format_timestamp_with_offset(dt, -5), "2025-06-15T07:00-05:00")
        self.assertEqual(format_timestamp_with_offset(dt, 2), "2025-06-15T14:00+02:00")


if __name__ == "__main__":
    unittest.main()
