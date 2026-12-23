"""ledger.py - read a CSV ledger and summarise it."""
import csv, io

SAMPLE = """date,market,theme,price,qty,fee,mine,result
2026-09-02,cut,rates,0.62,30,0.50,0.70,1
2026-09-05,storm,weather,0.20,50,0.56,0.30,0
2026-09-09,bill,politics,0.45,20,0.35,0.55,0
2026-09-12,cpi,rates,0.55,25,0.44,0.60,1
"""

def load(text):
    rows = list(csv.DictReader(io.StringIO(text)))
    for r in rows:
        for k in ("price", "fee", "mine"):
            r[k] = float(r[k])
        r["qty"], r["result"] = int(r["qty"]), int(r["result"])
        r["pnl"] = round(r["qty"] * (r["result"] - r["price"]) - r["fee"], 2)
    return rows

if __name__ == "__main__":
    rows = load(SAMPLE)
    print(sum(r["pnl"] for r in rows), sum(r["fee"] for r in rows))
