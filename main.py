#!/usr/bin/env python3
# A tiny out-of-office note, delivered with feline indifference.
import os
import sys
from pathlib import Path

# The single sentence this program exists to deliver.
LINE = "I am out of office until my human returns; for urgent matters, shake the treat bag and prepare to be ignored."
LIMIT = 160


def check(text):
    # Guard rails: present, brief, one line, properly punctuated.
    if not text.strip():
        raise ValueError("line must not be empty")
    if len(text) > LIMIT:
        raise ValueError(f"line exceeds {LIMIT} characters")
    if "\n" in text or "\r" in text:
        raise ValueError("line must stay on one line")
    if not text.endswith("."):
        raise ValueError("line must end with a period")


def output_folder():
    # Prefer the primary env var, then the make.fun fallback.
    chosen = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(chosen)


def main():
    check(LINE)
    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
