"""thin.py - a rough liquidity filter."""
def tradeable(spread, size_at_best, my_qty, trades_today, max_spread=0.03):
    problems = []
    if spread > max_spread:
        problems.append("wide")
    if size_at_best < my_qty:
        problems.append("shallow")
    if trades_today < 20:
        problems.append("quiet")
    return problems or ["ok"]

if __name__ == "__main__":
    print(tradeable(0.09, 12, 40, 3))
    print(tradeable(0.01, 800, 40, 500))
