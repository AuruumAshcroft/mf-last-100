#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun entry.

Writes one line (at most 280 characters) to /output/entry.txt saying
exactly what the entrant would spend their last $100 on and why.
"""

import os

ENTRY = (
    "I'd spend my last $100 on a big dinner for my mom, because she skipped "
    "her own meals for years so I could eat — this time, she sits down to a "
    "table full of food she didn't have to cook."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
