# Architecture

Orbit Weather CLI is organized into small, focused Python modules under `orbit/`:

- `orbit/cli.py`: argument parsing and command dispatch
- `orbit/units.py`: temperature and wind-speed conversions
- `orbit/cache.py`: observation caching layer
- `orbit/formatter.py`: human-readable report rendering
- `orbit/stations.py`: local JSON station dataset loader

Sample datasets live under `data/` and unit tests under `tests/`.
