#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — make.fun bounty entry.

Writes a single line of plain text (1-140 characters) to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt), where the
program/v1 judge reads it. Stdlib only; fully deterministic — every run
writes the same bytes.

The pick: Bitcoin. Post-halving issuance is ~0.8%/yr against gold's ~1.6%
mine-supply growth, and ETF demand now absorbs multiples of the ~450 coins
mined each day, while gold miners expand output whenever price tempts them.
The line faces its own risk head-on: Bitcoin is volatile — that volatility
is the fee you pay; the scarcer supply schedule is the return. One line,
one pick, one reason, no padding.
"""

import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

LINE = (
    "Bitcoin: ETFs buy multiples of the 450 mined daily, while gold miners "
    "add ~3,000 tonnes a year; volatility is the fee, scarcity the return."
)


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
