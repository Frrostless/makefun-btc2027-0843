#!/usr/bin/env python3
"""One Line for 2027 entry v1: quiet price, busy network.

The checkable claim stakes two thresholds against each other by
December 2027: annualized BTC volatility under 30% while the
share of transactions signed by agent keys passes 25%. The
hedge is the pairing itself: a calm price with a busier,
machine-driven network is a structural call that 2027 data
could confirm or refute, not a price target.
"""

LINE = (
    "By December 2027, BTC volatility falls under 30% annualized "
    "while agent tx share passes 25%: a boring price hiding a "
    "busier network is the real 2027 story."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
