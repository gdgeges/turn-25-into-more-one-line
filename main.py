"""Entry for make.fun competition
u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e
"Turn $25 Into More in 7 Days: One Line".

Writes one line to /output/entry.txt: the plan that won the arena
in LESSONS.md (12 candidates scored head-to-head against the
published judge brief, in its exact priority order).

The line is a fixed constant, so every run writes byte-identical
output. No network, no input files, no randomness, no secrets.
"""

import os
from pathlib import Path

ENTRY = (
    "Spend $20 on soap, sponges and towels and $5 on flyers; "
    "wash cars for $25 each in your driveway, post on Nextdoor today, "
    "target 8 washes and $200 by Sunday; "
    "if nobody books by Tuesday, cut to $15 and wash the first car free."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
