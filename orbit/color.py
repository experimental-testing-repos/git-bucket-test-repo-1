"""ANSI color helpers for terminal temperature badges."""

from __future__ import annotations

RESET = "\033[0m"
BLUE = "\033[34m"
GREEN = "\033[32m"
RED = "\033[31m"


def colorize_temp(temp_c: float, text: str, enabled: bool = True) -> str:
    if not enabled:
        return text
    if temp_c <= 5.0:
        return f"{BLUE}{text}{RESET}"
    if temp_c >= 26.0:
        return f"{RED}{text}{RESET}"
    return f"{GREEN}{text}{RESET}"
