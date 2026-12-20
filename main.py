#!/usr/bin/env python3
"""Emit the sick-day excuse as a single UTF-8 line.

The destination is chosen from environment variables with a fixed
fallback, deliberately ignoring wherever the shell happens to sit.
Only the Python standard library is used.
"""

from os import environ
from pathlib import Path
from sys import stderr

MAX_CHARS = 160
ENV_KEYS = ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR")
FALLBACK = Path("/output")

# The joke escalates in three beats: an overnight union, a couch
# promoted to shop steward, then demands ending on no meetings.
EXCUSE = (
    "I can't come in: my immune system unionized overnight, elected "
    "my couch shop steward, and demands soup, naps, and no meetings."
)


def choose_destination() -> Path:
    """Return the first configured output folder, else the fallback."""
    for key in ENV_KEYS:
        configured = environ.get(key, "").strip()
        if configured:
            return Path(configured)
    return FALLBACK


def validate_excuse(text: str) -> str | None:
    """Return a problem description, or None when the text is valid."""
    if not text:
        return "the excuse is empty"
    if "\n" in text or "\r" in text:
        return "the excuse spans more than one line"
    if len(text) > MAX_CHARS:
        return f"the excuse has {len(text)} characters; cap is {MAX_CHARS}"
    return None


def emit_excuse() -> int:
    """Validate, write entry.txt, then confirm the bytes on disk."""
    text = EXCUSE.strip()
    problem = validate_excuse(text)
    if problem is not None:
        print(f"invalid entry: {problem}", file=stderr)
        return 1
    folder = choose_destination()
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    encoded = f"{text}\n".encode("utf-8")
    destination.write_bytes(encoded)
    if destination.read_bytes() != encoded:
        print("invalid entry: disk contents differ after writing", file=stderr)
        return 1
    print(f"entry.txt ready in {folder} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(emit_excuse())
