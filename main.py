import os

ENTRY = "In 2027, BTC's floor is set in MWh, not dollars: if AI datacenters lock 10 GW of new load by Q4, miners' share of Texas flexible load falls under 30% and difficulty growth halves."

assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
