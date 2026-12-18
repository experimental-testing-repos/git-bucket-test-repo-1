"""Temperature and wind-speed unit conversion helpers."""


def celsius_to_fahrenheit(celsius: float) -> float:
    return (celsius * 9.0 / 5.0) + 32.0


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    return (fahrenheit - 32.0) * 5.0 / 9.0


def kph_to_mph(kph: float) -> float:
    return kph * 0.621371
