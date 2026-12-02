#!/usr/bin/env python3
"""Drama Queen Houseplant — writes one dramatic line from a neglected
houseplant to /output/entry.txt (falling back to a local output/ dir).

Gate (competition.yaml): entry.txt must be UTF-8 text of 1 to 140
characters, not only white space.
"""

import os
import sys

ENTRY = "You watered the cactus. The cactus. Three years I've lived here and you still call me 'the green one.'"

MIN_CHARS = 1
MAX_CHARS = 140


def main() -> None:
    text = ENTRY
    assert isinstance(text, str)
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, gate requires {MIN_CHARS}-{MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only white space"
    # Must be a single line.
    assert "\n" not in text, "entry must be one line"

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)

    print(text)
    print(f"[gate] {len(text)} chars, {len(text.encode('utf-8'))} bytes -> {out_path}")


if __name__ == "__main__":
    sys.exit(main())
