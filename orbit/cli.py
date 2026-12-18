"""Command-line entry point for Orbit Weather CLI."""

from __future__ import annotations

import argparse
from orbit.formatter import format_report
from orbit.units import celsius_to_fahrenheit

DEFAULT_OBSERVATION = {
    "city": "Solaria",
    "temp": 21.5,
    "condition": "Partly Cloudy",
    "humidity": 54,
}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="orbit", description="Orbit Weather CLI")
    parser.add_argument("--city", default="Solaria", help="City name to query")
    parser.add_argument("--unit", choices=["c", "f"], default="c", help="Temperature unit")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    obs = dict(DEFAULT_OBSERVATION, city=args.city)
    if args.unit == "f":
        obs["temp"] = celsius_to_fahrenheit(obs["temp"])
    print(format_report(obs, unit=args.unit))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
