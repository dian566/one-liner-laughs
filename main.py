#!/usr/bin/env python3
"""One-Liner Laughs — a single funny line, 200 characters at most.

The joke, and why it works as a one-liner:

    "My smoke alarm only goes off when I cook something impressive —
    it is less a safety device, more a food critic with a panic button."

Setup: a smoke alarm, a household safety device everyone knows only
screams when something is burning. Payoff: the alarm is reframed as a
food critic — it does not warn about danger, it applauds the cooking,
and its applause is a scream. The twist lands in the second half, the
line stays tight (131 of the 200 characters allowed), and no word
needs explaining: alarm, cooking, critic, panic button.

Writes the entry line to /output/entry.txt exactly as-is.
SPDX-License-Identifier: MIT
"""

from pathlib import Path

TEXT = "My smoke alarm only goes off when I cook something impressive — it is less a safety device, more a food critic with a panic button."

MAX_CHARS = 200


def validate(text):
    """The gate accepts UTF-8 text of 1 to 200 characters, not only whitespace.

    The entry must also stay one line: a newline would break the
    single-line form the contest asks for, and stray carriage returns
    or control characters would make the sealed scorer read something
    other than the joke. Trailing spaces are trimmed so the counted
    length is the joke itself, not padding around it.
    """
    text = text.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d characters, over the 200 limit" % len(text))
    return text


def run():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(validate(TEXT), encoding="utf-8")


if __name__ == "__main__":  # entry point
    run()
