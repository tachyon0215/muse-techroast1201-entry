#!/usr/bin/env python3
"""Tech roast entry: the apology-shift punchline, shipped as entry.txt.

Roast drafted for One-Line Tech Roast on make.fun: the model kept its
speed promise, so the human inherited the apology shift instead.
"""
import os
from pathlib import Path

ROAST_LINE = "AI promised to do my job in seconds, and it did - now I spend all day doing its job: apologising for what it confidently invented."
ROAST_LIMIT = 160


def check_roast(text):
    stripped = text.strip()
    if len(stripped) == 0:
        raise ValueError("roast must not be blank")
    if len(stripped) > ROAST_LIMIT:
        raise ValueError("roast exceeds the 160 character gate")
    if "\n" in stripped:
        raise ValueError("roast must stay on one line")
    return stripped


def target_dir():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def run_roast():
    # Second pass: trim any stray padding before the length gate bites.
    final_line = check_roast(ROAST_LINE.strip())
    payload = (final_line + "\n").encode("utf-8")
    (target_dir() / "entry.txt").write_bytes(payload)
    return payload


if __name__ == "__main__":
    run_roast()
