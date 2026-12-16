#!/usr/bin/env python3
"""Excuse for one more snooze: the pillow finally got supportive.

The gag turns a lumpy pillow into the only emotionally available
presence in the room, while the alarm just yells. A precise 6:42
timestamp makes the confession feel like it really happened.
"""

import os
from pathlib import Path

# 6:42 is the confession: nobody invents a minute that specific.
EXCUSE = (
    "I hit snooze because my pillow finally stopped being lumpy "
    "and started being emotionally available at 6:42."
)


def guard(text: str) -> str:
    """Enforce the one-line, 120-character gate before writing."""
    cleaned = text.strip()
    if cleaned != text or not cleaned:
        raise ValueError("excuse must be non-empty with no padding")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("excuse must stay on exactly one line")
    if len(cleaned) > 120:
        raise ValueError(f"excuse is {len(cleaned)} chars, gate is 120")
    for anchor in ("snooze", "pillow", "lumpy", "emotionally available", "6:42"):
        if anchor not in cleaned:
            raise ValueError(f"missing joke anchor: {anchor}")
    return cleaned


def emit() -> Path:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(guard(EXCUSE), encoding="utf-8")
    return target


if __name__ == "__main__":
    print(emit().read_text(encoding="utf-8"))
