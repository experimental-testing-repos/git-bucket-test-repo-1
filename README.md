> **Experimental Testing Repository — Not for Production Use**
>
> - **Purpose:** Built strictly for testing open-source developer tools against realistic, messy live Git/GitHub data. Use at your own risk.
> - **100% Fictional:** All names, modules, data, and scenarios in this repository are fictional. Any resemblance to real persons, companies, or projects is purely coincidental.
> - **AI-Generated:** This repository (including its git history, code, and pull requests) was generated with AI assistance with intentionally varying levels of complexity and slop.
> - **Community Welcome:** Others are welcome to use this repository for testing or open issues/PRs suggesting improvements to the test cases.
> - **License:** Dual-licensed under **MIT OR Apache-2.0** at your option.

> **WARNING: SYNTHETIC testing / TEST FIXTURE**
>
> This repository is a synthetic, intentionally messy testing/test fixture created to test `git-bucket` / `gh-bucket` branch folding, conflict attribution, and bisection.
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

