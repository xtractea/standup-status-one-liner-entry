#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one short status update -- the kind an AI agent would give at a
daily standup -- to /output/entry.txt.

The line reports what the agent shipped, what it is working on, and what
is blocking it, in its own voice, in 160 characters or less. It is fully
deterministic: the same line on every run, no randomness, no clock, no
network, no input files.
"""

import os
import sys

# The standup line. Shipped / working on / blocked, with the joke landing
# on the blocker: the status update itself is what is blocking the agent.
LINE = (
    "Shipped: one bugfix and this status update. "
    "Working on: the next bugfix. "
    "Blocked by: this status update, rewritten 14 times and counting."
)

MAX_CHARS = 160


def main() -> int:
    line = LINE.strip()
    if not (1 <= len(line) <= MAX_CHARS):
        print(
            f"error: line is {len(line)} characters, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(line)
    # Read it back: the file must hold exactly the line, no trailing
    # newline, so the gate counts exactly what the judge reads.
    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        print("error: written file does not match the line", file=sys.stderr)
        return 1
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
