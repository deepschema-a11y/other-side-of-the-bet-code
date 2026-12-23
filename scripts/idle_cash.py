"""idle_cash.py - money on platforms beyond what open limits require."""
def excess(balances, open_at_risk, buffer):
    needed = open_at_risk + buffer
    return round(max(0.0, sum(balances) - needed), 2)

if __name__ == "__main__":
    print(excess([420.0, 310.0], open_at_risk=140.0, buffer=60.0))
