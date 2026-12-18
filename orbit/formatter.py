"""Plain-text terminal formatting for weather reports."""

from __future__ import annotations

from typing import Any, Mapping


def format_report(observation: Mapping[str, Any], unit: str = "C") -> str:
    city = observation.get("city", "Unknown")
    temp = float(observation.get("temp", 0.0))
    condition = observation.get("condition", "Clear")
    humidity = observation.get("humidity")
    temp_str = f"{temp:.1f}°{unit.upper()}"
    if humidity is None:
        return f"{city}: {temp_str} ({condition})"
    return f"{city}: {temp_str} ({condition}, {humidity}% humidity)"
