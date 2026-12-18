"""Exponential backoff retry helper for station fetches."""

from __future__ import annotations

from typing import Callable, TypeVar

T = TypeVar("T")


def compute_backoff_seconds(attempt: int, base: float = 0.5, cap: float = 16.0) -> float:
    if attempt < 0:
        raise ValueError("attempt must be non-negative")
    return min(cap, base * (2 ** attempt))


def retry_call(fn: Callable[[], T], max_attempts: int = 3) -> T:
    last_error: Exception | None = None
    for _ in range(max_attempts):
        try:
            return fn()
        except Exception as exc:
            last_error = exc
    assert last_error is not None
    raise last_error
