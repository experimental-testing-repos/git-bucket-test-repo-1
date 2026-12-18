"""Unit tests for CSV export."""

import unittest
from orbit.csv_export import export_observations_csv


class TestCsvExport(unittest.TestCase):
    def test_export_header_and_row(self) -> None:
        csv_text = export_observations_csv([
            {"city": "Solaria", "temp": 21.5, "condition": "Clear", "humidity": 50}
        ])
        lines = csv_text.strip().splitlines()
        self.assertEqual(lines[0], "city,temp,condition,humidity")
        self.assertEqual(lines[1], "Solaria,21.5,Clear,50")


if __name__ == "__main__":
    unittest.main()
