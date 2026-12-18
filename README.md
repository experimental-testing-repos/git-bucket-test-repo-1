> **WARNING: SYNTHETIC DEMO / TEST FIXTURE**
>
> This repository is a synthetic, intentionally messy demo/test fixture created to test `git-bucket` / `gh-bucket` branch folding, conflict attribution, and bisection.
> It is **NOT** for real production use.
> Dual-licensed under MIT OR Apache-2.0.

# Orbit Weather CLI

A lightweight, fictional Python command-line utility for inspecting weather observations and unit conversions.

## Quick Start

```bash
python3 -m orbit.cli --city "Solaria" --unit c
python3 -m orbit.cli --city "Vespera" --unit f
```

## Running Tests

```bash
python3 -m unittest discover -s tests
```

## Modules

- `orbit/cli.py` — command-line argument parsing and entry point
- `orbit/units.py` — temperature and wind-speed unit conversions
- `orbit/cache.py` — in-memory observation cache
- `orbit/formatter.py` — terminal output formatting
- `orbit/stations.py` — fictional station dataset loader

## License

Licensed under either of Apache License, Version 2.0 or MIT license at your option.
