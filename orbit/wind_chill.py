"""Wind chill calculation helper (metric formula)."""

from __future__ import annotations


def calculate_wind_chill_c(temp_c: float, wind_kph: float) -> float:
    """Calculate apparent wind chill temperature in Celsius."""
    if temp_c > 10.0 or wind_kph <= 4.8:
        return round(temp_c, 2)
    v_pow = wind_kph ** 0.16
    chill = 13.12 + 0.6215 * temp_c - 11.37 * v_pow + 0.3965 * temp_c * v_pow
    return round(chill, 2)
