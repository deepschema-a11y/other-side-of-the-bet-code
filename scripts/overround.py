"""overround.py - excess cost across all outcomes of one event."""
def excess(asks):
    return round(sum(asks.values()) - 1, 4)

def normalise(asks):
    total = sum(asks.values())
    return {k: round(v / total, 3) for k, v in asks.items()}

if __name__ == "__main__":
    asks = {"A": 0.44, "B": 0.31, "C": 0.16, "D": 0.09, "Other": 0.06}
    print(excess(asks))
    print(normalise(asks))
