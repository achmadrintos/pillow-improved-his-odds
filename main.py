"""Pillow Improved His Odds: the pillow's alibi in one funny line.

The judge brief rewards an unexpected punchline, a distinct pillow
voice with its own logic and nerve, and immediate clarity inside
160 characters. The twist here is arithmetic: muffling two of three
alarms is reframed, deadpan, as an improvement in the odds.
"""

from os import environ
from pathlib import Path

# Revised after a local run: kept the arithmetic, cut every extra word.
# One crisp line, spoken by the pillow defending itself.
# No padding and no second, weaker joke after the punchline.
ENTRY = (
    "He set three alarms, I muffled two—technically, "
    "I improved his odds of being on time."
)
MAX_CHARS = 160


def entry_text() -> str:
    """Validate the gate and the brief locally, then add a newline."""
    entry = ENTRY
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) + 1 > MAX_CHARS:
        raise ValueError(f"entry is {len(entry) + 1} chars; gate is {MAX_CHARS}")
    # The pillow, the alarms and the late-making must all be clear.
    assert "alarms" in entry and "muffled" in entry
    assert "\n" not in entry
    return f"{entry}\n"


def emit() -> Path:
    """Write entry.txt into the harness output folder."""
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(entry_text(), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
