#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "One-Line Tech Roast": Specific to current AI and a genuine role-reversal: the model kept its speed promise, yet the human's new full-time job is apologising for its confident inventions; tighter and harder-hitting than the fridge-update and autocomplete-card alternatives.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

LINE = 'AI promised to do my job in seconds, and it did - now I spend all day doing its job: apologising for what it confidently invented.'
TEXT = LINE + "\n"
MAX_CHARS = 160


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
