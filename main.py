"""Pillow Improved His Odds: make.fun bounty entry."""

from os import environ
from pathlib import Path

ENTRY = 'He set three alarms, I muffled two—technically, I improved his odds of being on time.'
MAX_CHARS = 160


def entry_text() -> str:
    """Validate the gate locally, then add a trailing newline."""
    entry = ENTRY
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) + 1 > MAX_CHARS:
        raise ValueError(f"entry is {len(entry) + 1} chars; gate is {MAX_CHARS}")
    assert "alarms" in entry and "muffled" in entry
    return f"{entry}\n"


def emit() -> Path:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(entry_text(), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
