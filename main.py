import os

ENTRY = "By December 2027, BTC volatility falls under 30% annualized while agent tx share passes 25%: a boring price hiding a busier network is the real 2027 story."

assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
