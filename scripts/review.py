"""review.py - turn a week of rows into a short report."""
def report(rows, limits):
    net = round(sum(r["pnl"] for r in rows), 2)
    fees = round(sum(r["fee"] for r in rows), 2)
    broken = [r["market"] for r in rows if r["at_risk"] > limits["per_market"]]
    silent = [r["market"] for r in rows if not r["reason"]]
    return {"trades": len(rows), "net": net, "fees": fees,
            "oversized": broken, "no_reason": silent,
            "stop_month": -net >= limits["month"]}

if __name__ == "__main__":
    week = [{"market": "a", "pnl": -18.0, "fee": 0.4, "at_risk": 18, "reason": "data"},
            {"market": "b", "pnl": -61.0, "fee": 1.1, "at_risk": 60, "reason": ""}]
    print(report(week, {"per_market": 20, "month": 75}))
