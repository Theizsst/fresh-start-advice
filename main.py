#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt. The line must be one sentence, plain words,
actionable today, 1-120 characters (the sealed gate's rule).
"""

import os

ADVICE = (
    "Start with the smallest thing you can finish today; "
    "finishing it is what teaches you the next step."
)

MAX_CHARS = 120

# Worn phrases the judge's brief explicitly penalises: journeys,
# chapters, silver linings. The line must stay fresh.
BANNED = ("journey", "chapter", "silver lining")


def validate(line: str) -> None:
    text = line.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if text.count(".") > 1 or "?" in text or "!" in text:
        raise ValueError("entry must be a single sentence")
    if not text[0].isupper():
        raise ValueError("entry must start with a capital letter")
    lowered = text.lower()
    for phrase in BANNED:
        if phrase in lowered:
            raise ValueError(f"entry uses worn phrase: {phrase!r}")


def main() -> None:
    validate(ADVICE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ADVICE.strip() + "\n")
    print(f"wrote {len(ADVICE.strip())} chars to {path}")


if __name__ == "__main__":
    main()
