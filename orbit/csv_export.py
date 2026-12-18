"""CSV export helper for weather observation lists."""

from __future__ import annotations

import csv
import io
from typing import Any, Mapping, Sequence

FIELDS = ("city", "temp", "condition", "humidity")


def export_observations_csv(observations: Sequence[Mapping[str, Any]]) -> str:
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=FIELDS, extrasaction="ignore")
    writer.writeheader()
    for obs in observations:
        writer.writerow(obs)
    return buffer.getvalue()
