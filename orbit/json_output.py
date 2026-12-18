"""JSON serialization for weather observations."""

from __future__ import annotations

import json
from typing import Any, Mapping


def render_json_report(observation: Mapping[str, Any], pretty: bool = True) -> str:
    indent = 2 if pretty else None
    return json.dumps(dict(observation), indent=indent, sort_keys=True)
