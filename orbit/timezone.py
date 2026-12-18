"""Timezone offset formatting helpers for observation timestamps."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone


def format_timestamp_with_offset(utc_dt: datetime, offset_hours: int) -> str:
    tz = timezone(timedelta(hours=offset_hours))
    local_dt = utc_dt.astimezone(tz)
    return local_dt.isoformat(timespec="minutes")
