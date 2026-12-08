#!/usr/bin/env python3
"""Write one original one-line joke to /output/entry.txt.

The joke is a single line of plain text, 1-280 characters, non-blank.
This program validates the gate itself before writing, so a bad joke
never reaches the output file.
"""

import sys
from pathlib import Path

JOKE = (
    "I asked my AI assistant to help me relax, so it booked a meeting "
    "with myself, then cancelled it and emailed me the minutes."
)

OUTPUT_PATH = Path("/output/entry.txt")


def check_joke(text: str) -> list[str]:
    """Return a list of gate failures; empty means the joke passes."""
    problems = []
    if not text.strip():
        problems.append("joke is blank")
    if not 1 <= len(text) <= 280:
        problems.append(f"joke is {len(text)} characters, must be 1-280")
    if "\n" in text or "\r" in text:
        problems.append("joke must be a single line")
    return problems


def main() -> int:
    problems = check_joke(JOKE)
    if problems:
        for problem in problems:
            print(f"gate failed: {problem}", file=sys.stderr)
        return 1
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(JOKE + "\n", encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the joke.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != JOKE + "\n":
        print("gate failed: written file does not match the joke", file=sys.stderr)
        return 1
    print(f"wrote {len(JOKE)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
