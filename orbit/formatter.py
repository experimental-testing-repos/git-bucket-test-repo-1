"""Plain-text terminal formatting for weather reports."""

from typing import Mapping, Any


def format_report(observation: Mapping[str, Any], unit: str = "C") -> str:
    city = observation.get("city", "Unknown")
    temp = observation.get("temp", 0.0)
    condition = observation.get("condition", "Clear")
    humidity = observation.get("humidity", 0)
    return f"{city}: {temp:.1f}°{unit.upper()} ({condition}, {humidity}% humidity)"
