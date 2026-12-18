"""In-memory and optional disk-backed cache for weather observations."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class ObservationCache:
    def __init__(self, disk_path: Path | None = None) -> None:
        self._store: dict[str, Any] = {}
        self._disk_path = disk_path
        if self._disk_path and self._disk_path.exists():
            self._load_from_disk()

    def _load_from_disk(self) -> None:
        assert self._disk_path is not None
        with self._disk_path.open("r", encoding="utf-8") as handle:
            data = json.load(handle)
        if isinstance(data, dict):
            self._store = data

    def _flush_to_disk(self) -> None:
        if not self._disk_path:
            return
        self._disk_path.parent.mkdir(parents=True, exist_ok=True)
        with self._disk_path.open("w", encoding="utf-8") as handle:
            json.dump(self._store, handle, indent=2, sort_keys=True)

    def get(self, key: str) -> Any | None:
        return self._store.get(key)

    def set(self, key: str, value: Any) -> None:
        self._store[key] = value
        self._flush_to_disk()

    def clear(self) -> None:
        self._store.clear()
        self._flush_to_disk()
