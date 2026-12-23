"""attribution.py - split a result into forecasting and costs."""
def split(trades, transfer_costs=0.0):
    skill = sum(t["qty"] * (t["result"] - t["mid"]) for t in trades)
    spread = sum(t["qty"] * (t["price"] - t["mid"]) for t in trades)
    fees = sum(t["fee"] for t in trades)
    return {"forecasting": round(skill, 2), "spread": round(-spread, 2),
            "fees": round(-fees, 2), "transfers": -transfer_costs,
            "net": round(skill - spread - fees - transfer_costs, 2)}

if __name__ == "__main__":
    sample = [{"qty": 100, "result": 1, "mid": 0.60, "price": 0.61, "fee": 1.67},
              {"qty": 100, "result": 0, "mid": 0.40, "price": 0.42, "fee": 1.71}]
    print(split(sample, transfer_costs=2.0))
