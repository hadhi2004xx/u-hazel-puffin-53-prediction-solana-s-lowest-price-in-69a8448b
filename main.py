#!/usr/bin/env python3
"""One-line SOL lowest-price prediction for the next 24 hours.

Writes a single committed trading call to /output/entry.txt:
one exact price (a round-number support level) plus a short
level-based reason. Deterministic: constant output, no clock,
no randomness, no network, stdlib only.
"""

import os
import re

PRICE_LEVEL = 120  # USD, round-number support level
REASON = "bids stack at the round-number level, wick then reclaim"

LINE = f"SOL bottoms at ${PRICE_LEVEL}: {REASON}."


def main() -> None:
    # Gate self-check: one line, 1-180 chars, exactly one price.
    assert "\n" not in LINE and 1 <= len(LINE) <= 180
    assert len(re.findall(r"\$\d+", LINE)) == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
