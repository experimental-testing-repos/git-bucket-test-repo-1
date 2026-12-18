"""In-memory and optional disk-backed cache with TTL expiry for weather observations."""

from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any


class ObservationCache:
    def __init__(self, disk_path: Path | None = None, ttl_seconds: float | None = None) -> None:
        self._store: dict[str, dict[str, Any]] = {}
        self._disk_path = disk_path
        self._ttl_seconds = ttl_seconds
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
        entry = self._store.get(key)
        if entry is None:
            return None
        expires_at = entry.get("expires_at")
        if expires_at is not None and time.time() > expires_at:
            del self._store[key]
            self._flush_to_disk()
            return None
        return entry.get("value")

    def set(self, key: str, value: Any) -> None:
        expires_at = (time.time() + self._ttl_seconds) if self._ttl_seconds is not None else None
        self._store[key] = {"value": value, "expires_at": expires_at}
        self._flush_to_disk()

    def clear(self) -> None:
        self._store.clear()
        self._flush_to_disk()
