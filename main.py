#!/usr/bin/env python3
"""One Line for 2027 entry v3: the floor is set in MWh.

The checkable claim is an energy bid, not a price target:
if AI datacenters lock 10 GW of new load by Q4 2027, miners'
share of Texas flexible load falls under 30% and BTC
difficulty growth halves. The flow (AI load), the named
arena (Texas flexible load) and the stop-loss (difficulty
growth) give the end of 2027 three ways to prove it wrong.
"""

LINE = (
    "In 2027, BTC's floor is set in MWh, not dollars: if AI "
    "datacenters lock 10 GW of new load by Q4, miners' share of "
    "Texas flexible load falls under 30% and difficulty growth halves."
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
