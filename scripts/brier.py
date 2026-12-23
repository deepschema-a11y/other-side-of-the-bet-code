"""brier.py - score your probabilities and the market's on the same events."""
def brier(pairs):
    return round(sum((p - y) ** 2 for p, y in pairs) / len(pairs), 4)

if __name__ == "__main__":
    data = [(0.70, 0.62, 1), (0.30, 0.20, 0), (0.55, 0.45, 0), (0.60, 0.55, 1), (0.10, 0.15, 0)]
    mine = brier([(m, y) for m, _, y in data])
    market = brier([(p, y) for _, p, y in data])
    print("mine", mine, "market", market)
