"""by_group.py - net result grouped by any column of the ledger."""
import collections

def group(rows, key):
    out = collections.defaultdict(lambda: [0, 0.0])
    for r in rows:
        out[r[key]][0] += 1
        out[r[key]][1] += r["pnl"]
    return {k: (n, round(v, 2)) for k, (n, v) in out.items()}

def price_band(p):
    return "under 10c" if p < 0.10 else "10-90c" if p <= 0.90 else "over 90c"

if __name__ == "__main__":
    rows = [{"price": 0.06, "pnl": -6.0}, {"price": 0.55, "pnl": 9.0}, {"price": 0.95, "pnl": 1.0}]
    for r in rows:
        r["band"] = price_band(r["price"])
    print(group(rows, "band"))
