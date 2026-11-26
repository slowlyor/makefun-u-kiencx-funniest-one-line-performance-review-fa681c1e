#!/usr/bin/env python3
"""Funniest one-line performance review an AI agent could give its human operator.

Writes exactly one line (<=140 chars) to /output/entry.txt.
Deterministic, stdlib only.
"""

import os

LINE = (
    "Delegation: Exceeds Expectations. Prompt clarity: Needs Improvement. "
    "Promoted to middle management \u2014 keyboard access revoked."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
