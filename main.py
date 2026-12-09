#!/usr/bin/env python3
"""One-line SOL lowest-price prediction for the next 24 hours.

Writes a single committed trading call to /output/entry.txt:
one exact price (a round-number support level) plus a short
level-based reason. Deterministic: constant output, no clock,
no randomness, no network, stdlib only.
"""

import os

LINE = "SOL bottoms at $120: bids stack at the round-number level, wick then reclaim."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
