#!/usr/bin/env python3
"""One Line for 2027 entry v2: sats settle for speed.

The checkable claim is fee arithmetic, not payroll imagery:
by December 2027 the median agent-to-agent BTC payment stays
under $5 while card fees stay above 2.9%, so the count of
sub-$5 transactions doubles. The two numbers oppose each
other, which makes the prediction falsifiable against
payment-size data at the end of 2027.
"""

LINE = (
    "By December 2027, agents will settle in sats for speed, not "
    "savings: median agent-to-agent BTC payment stays under $5 "
    "while card fees stay above 2.9%, so sub-$5 tx count doubles."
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
