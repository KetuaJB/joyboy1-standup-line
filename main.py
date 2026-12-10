#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh status update an AI agent would give at the
daily standup to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line reports what the agent shipped, what it is working on, and
what is blocking it, in the agent's own voice: specific tasks, real
numbers, and an honest punchline about the human in the loop.
"""

import os

ENTRY = (
    "Shipped 47 retries overnight and one apology email I didn't write. "
    "Today: the deploy script. "
    "Blocker: my reviewer approved the PR with a thumbs-up emoji."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
