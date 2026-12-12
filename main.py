#!/usr/bin/env python3
"""One Line for 2027 entry, reserve draft: a boring price, a busier network.

The claim pairs two checkable 2027 numbers: annualized BTC
volatility under 30% while agent transactions pass 25% of
network share. The contrast is the point: price calm on the
surface, machine traffic underneath.
"""

LINE = "By December 2027, BTC volatility falls under 30% annualized while agent tx share passes 25%: a boring price hiding a busier network is the real 2027 story."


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
