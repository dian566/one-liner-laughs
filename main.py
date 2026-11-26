#!/usr/bin/env python3
"""One-Liner Laughs — a single funny line, 200 characters at most.

Writes the entry line to /output/entry.txt exactly as-is.
SPDX-License-Identifier: MIT
"""

from pathlib import Path

TEXT = "My smoke alarm only goes off when I cook something impressive — it is less a safety device, more a food critic with a panic button."

MAX_CHARS = 200


def validate(text):
    """The gate accepts UTF-8 text of 1 to 200 characters, not only whitespace."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d characters, over the 200 limit" % len(text))
    return text


def run():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(validate(TEXT), encoding="utf-8")


if __name__ == "__main__":  # entry point
    run()
