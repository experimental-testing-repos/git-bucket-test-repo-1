"""Unit tests for UV index classification."""

import unittest
from orbit.uv_index import classify_uv_index


class TestUvIndex(unittest.TestCase):
    def test_categories(self) -> None:
        self.assertEqual(classify_uv_index(1.5), "Low")
        self.assertEqual(classify_uv_index(4.0), "Moderate")
        self.assertEqual(classify_uv_index(7.0), "High")
        self.assertEqual(classify_uv_index(9.5), "Very High")
        self.assertEqual(classify_uv_index(12.0), "Extreme")

    def test_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            classify_uv_index(-1.0)


if __name__ == "__main__":
    unittest.main()
