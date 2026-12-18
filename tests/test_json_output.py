"""Unit tests for JSON output rendering."""

import json
import unittest
from orbit.json_output import render_json_report


class TestJsonOutput(unittest.TestCase):
    def test_roundtrip(self) -> None:
        payload = {"city": "Solaria", "temp": 21.5}
        rendered = render_json_report(payload, pretty=False)
        self.assertEqual(json.loads(rendered), payload)


if __name__ == "__main__":
    unittest.main()
