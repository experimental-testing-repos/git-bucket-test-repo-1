"""Experimental ASCII radar grid prototype (WIP)."""

from __future__ import annotations

SYMBOLS = {0: ".", 1: ":", 2: "*", 3: "#"}


def render_radar_grid(grid: list[list[int]]) -> str:
    """Render a 2D precipitation intensity grid (0-3) as ASCII art."""
    rows = []
    for row in grid:
        rows.append("".join(SYMBOLS.get(cell, "?") for cell in row))
    return "\n".join(rows)
