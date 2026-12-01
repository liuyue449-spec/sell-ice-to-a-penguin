#!/usr/bin/env python3
"""Sell ice to a penguin, in one line.

Writes the pitch to entry.txt. By default that is /output/entry.txt;
when the harness sets MAKEFUN_OUTPUT_DIR, entry.txt goes inside that
directory instead. Deterministic: no network, no clock, no randomness
-- every run writes the same bytes.
"""

import os
from pathlib import Path

LINE = (
    "You belly-slide on the free stuff all day. "
    "This cube is single-origin glacier, aged ten thousand years "
    "\u2014 taste the difference, and watch the whole rookery "
    "pretend not to be jealous."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_dir / "entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
