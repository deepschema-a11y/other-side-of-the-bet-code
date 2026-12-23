"""consistency.py - check that nested events are priced in order."""
def violations(pairs, prices):
    """pairs: (narrower, wider) - narrower should not cost more"""
    return [(a, b) for a, b in pairs if prices[a] > prices[b]]

if __name__ == "__main__":
    prices = {"cut by March": 0.41, "cut by June": 0.38, "wins office": 0.22, "nominated": 0.47}
    pairs = [("cut by March", "cut by June"), ("wins office", "nominated")]
    print(violations(pairs, prices))
