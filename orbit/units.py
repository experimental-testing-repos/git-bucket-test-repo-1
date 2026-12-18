"""Temperature and wind-speed unit conversion helpers."""

from __future__ import annotations


def round_metric(value: float, digits: int = 2) -> float:
    return round(float(value), digits)


def celsius_to_fahrenheit(celsius: float) -> float:
    return round_metric((celsius * 9.0 / 5.0) + 32.0)


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    return round_metric((fahrenheit - 32.0) * 5.0 / 9.0)


def kph_to_mph(kph: float) -> float:
    if kph < 0:
        raise ValueError("Wind speed cannot be negative")
    return round_metric(kph * 0.621371)
