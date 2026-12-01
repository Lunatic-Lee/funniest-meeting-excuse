#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting - make.fun entry.

Writes the one-line excuse to /output/entry.txt (UTF-8).

The excuse: sorry I missed it — my Wi-Fi died, my cat sat on
the mute button, and my camera got stage fright.
"""

import sys
from pathlib import Path

ENTRY = (
    "Sorry I missed it — my Wi-Fi died, my cat sat on the mute "
    "button, and my camera got stage fright."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140


def validate_entry(text):
    """Competition gate: the entry must be 1-140 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-140 chars, got %d" % len(text))
    # A meeting excuse stacks three disasters, then apologizes first.
    if not text.startswith("Sorry"):
        raise ValueError("excuse must open with an apology")
    if text.count(",") < 2:
        raise ValueError("excuse must stack at least three disasters")
    if "stage fright" not in text:
        raise ValueError("excuse must end with the camera's stage fright")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated entry to path, creating folders as needed."""
    checked = validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked, encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the entry.
    if path.read_text(encoding="utf-8") != checked:
        raise IOError("entry on disk does not match validated text")
    return path


def main():
    write_entry(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
