"""mined.py - the best of many useless rules looks good by chance."""
import random

def best_rule(rules=200, trades=60, seed=4):
    rng = random.Random(seed)
    rates = [sum(rng.random() < 0.5 for _ in range(trades)) / trades for _ in range(rules)]
    best = max(range(rules), key=rates.__getitem__)
    later = sum(rng.random() < 0.5 for _ in range(trades)) / trades
    return round(rates[best], 3), round(later, 3)

if __name__ == "__main__":
    print(best_rule())
