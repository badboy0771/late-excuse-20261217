#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes one short excuse to /output/entry.txt: the line a real person
would actually send when running behind. The excuse earns its laugh
from a specific, slightly absurd domestic detail -- a small child,
a rice cooker, and lunch that starts smelling like sneakers -- rather
than a generic traffic jam. It stays believable: anyone who has lived
with a three-year-old knows objects turn up in impossible places,
and the smell is exactly how you would find them.

Stdlib only, no network, no reads outside this repository.
"""

import os
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140
MIN_CHARS = 1

# The excuse, assembled from its beats so each one reads on its own.
# Beat 1: the apology a real person sends, plain and immediate,
#         with the culprit named -- a 3-year-old, not "my kid".
# Beat 2: the impossible hiding place: shoes inside a rice cooker,
#         an appliance no adult would ever think to check.
# Beat 3: the sensory punchline that makes it believable -- you do
#         not find hidden shoes by looking, you find them because
#         lunch has started smelling like sneakers.
# No traffic, no alarm clock, no cat: one warm, specific, sendable
# line that a boss or friend would read, laugh at, and accept.
BEATS = (
    "Sorry I'm late \u2014 my 3-year-old hid my shoes in the rice cooker, ",
    "and I only found them when lunch started smelling like sneakers.",
)


def build_excuse() -> str:
    """Join the beats into the single entry line."""
    return "".join(BEATS)


def check_gate(line: str) -> str:
    """Enforce the scorer's gate: 1-140 UTF-8 chars, not whitespace only."""
    text = line.strip()
    if len(text) < MIN_CHARS:
        raise ValueError("excuse must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} chars, over {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("excuse must be a single line")
    text.encode("utf-8")
    return text


def write_entry() -> str:
    """Validate the line and write it directly to /output/entry.txt."""
    line = check_gate(build_excuse())
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)
    return line


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
