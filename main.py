#!/usr/bin/env python3
"""Write a one-line alarm clock review to entry.txt.

The review is a fixed string, so every run produces byte-identical
output. Validation guards the competition's format limits: exactly
one line, between 1 and 140 characters.
"""

import os
from pathlib import Path

# Five stars for effectiveness, zero mercy for the snooze button:
# pressing it does not cancel the alarm, it merely postpones the
# confrontation with a louder, more determined opponent.
LINE = (
    "★★★★★ Snooze just reschedules the trauma: nine minutes "
    "later it's back, louder, like a landlord collecting rent "
    "from my dreams."
)


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the format."""
    if not line or line != line.strip():
        raise ValueError("review must be non-empty without outer padding")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"review is {len(line)} chars; limit is 1-140")
    return line


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    payload = validate(LINE) + "\n"
    (output_dir / "entry.txt").write_text(payload, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
