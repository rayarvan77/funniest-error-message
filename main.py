#!/usr/bin/env python3
"""Funniest error message for real life, for the make.fun bounty.

Writes a single sentence (at most 25 words, at most 180 characters)
to /output/entry.txt: an error message for an everyday human problem,
complete with a realistic error code.

Deterministic, standard library only, no network access.
"""

from pathlib import Path

ENTRY = (
    "Error 404: Dinner not found \u2014 your fridge holds one pickle "
    "and a light that judges your life choices."
)

MAX_CHARS = 180
MAX_WORDS = 25


def write_entry(text: str) -> Path:
    """Write *text* to /output/entry.txt, falling back to ./output."""
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    return out


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    assert len(text.split()) <= MAX_WORDS, f"entry is {len(text.split())} words"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert "\n" not in text, "entry must be a single line"
    path = write_entry(text)
    print(f"wrote {len(text)} chars, {len(text.split())} words to {path}")


if __name__ == "__main__":
    main()
