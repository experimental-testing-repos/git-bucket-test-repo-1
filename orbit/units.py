"""Temperature and wind-speed unit conversion helpers."""

from __future__ import annotations

KELVIN_OFFSET = 273.15


def round_metric(value: float, digits: int = 2) -> float:
    return round(float(value), digits)


def celsius_to_fahrenheit(celsius: float) -> float:
    return round_metric((celsius * 9.0 / 5.0) + 32.0)


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    return round_metric((fahrenheit - 32.0) * 5.0 / 9.0)


def celsius_to_kelvin(celsius: float) -> float:
    kelvin = celsius + KELVIN_OFFSET
    if kelvin < 0:
        raise ValueError("Temperature cannot be below absolute zero")
    return round_metric(kelvin)


def kelvin_to_celsius(kelvin: float) -> float:
    if kelvin < 0:
        raise ValueError("Kelvin temperature cannot be negative")
    return round_metric(kelvin - KELVIN_OFFSET)


def kph_to_mph(kph: float) -> float:
    if kph < 0:
        raise ValueError("Wind speed cannot be negative")
    return round_metric(kph * 0.621371)
