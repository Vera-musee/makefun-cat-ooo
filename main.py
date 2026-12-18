"""A tiny out-of-office note, delivered with feline indifference."""

import os
from pathlib import Path

# The message itself: polite on the surface, unhelpful underneath.
NOTE = "I am out of office until my human returns; for urgent matters, shake the treat bag and prepare to be ignored."


def check(note):
    """Refuse anything that would make a poor one-line auto-reply."""
    if not note.strip():
        raise ValueError("note must not be empty")
    if len(note) > 160:
        raise ValueError("note is longer than 160 characters")
    if "\n" in note or "\r" in note:
        raise ValueError("note must fit on a single line")
    if not note.endswith("."):
        raise ValueError("note must end with a period")
    return note


def destination():
    """Pick the output folder from the environment, in priority order."""
    chosen = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(chosen)


def main():
    line = check(NOTE)
    folder = destination()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
