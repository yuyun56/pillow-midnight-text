#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight.

Writes one short funny line (within 140 characters, ending with a
period) to /output/entry.txt: the message a pillow sends at midnight.
"""
import os

ENTRY = (
    "u up? I am, pinned under your head at midnight while you "
    "rehearse tomorrow's argument for the ninth time."
)

MAX_CHARS = 140


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.endswith("."):
        raise ValueError("entry must finish with a period")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
