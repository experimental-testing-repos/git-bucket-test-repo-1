"""UV index classification helpers."""

from __future__ import annotations


def classify_uv_index(index: float) -> str:
    if index < 0:
        raise ValueError("UV index cannot be negative")
    if index < 3:
        return "Low"
    if index < 6:
        return "Moderate"
    if index < 8:
        return "High"
    if index < 11:
        return "Very High"
    return "Extreme"
