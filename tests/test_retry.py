"""Unit tests for retry backoff helpers."""

import unittest
from orbit.retry import compute_backoff_seconds, retry_call


class TestRetry(unittest.TestCase):
    def test_backoff_caps(self) -> None:
        self.assertEqual(compute_backoff_seconds(0, base=1.0, cap=8.0), 1.0)
        self.assertEqual(compute_backoff_seconds(4, base=1.0, cap=8.0), 8.0)

    def test_retry_succeeds_after_transient_error(self) -> None:
        calls = {"count": 0}

        def flaky() -> str:
            calls["count"] += 1
            if calls["count"] < 2:
                raise RuntimeError("transient")
            return "ok"

        self.assertEqual(retry_call(flaky, max_attempts=3), "ok")


if __name__ == "__main__":
    unittest.main()
