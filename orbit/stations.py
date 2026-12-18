"""Load and query fictional weather station datasets."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

DEFAULT_STATIONS_PATH = Path(__file__).resolve().parent.parent / "data" / "sample_stations.json"


def load_stations(path: Path = DEFAULT_STATIONS_PATH) -> list[dict[str, Any]]:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def find_station(city: str, path: Path = DEFAULT_STATIONS_PATH) -> dict[str, Any] | None:
    target = city.strip().lower()
    for station in load_stations(path):
        if str(station.get("city", "")).lower() == target:
            return station
    return None
