"""luck_test.py - share of random worlds that match or beat your result."""
import random

def p_value(trades, actual, worlds=5000, seed=7):
    rng = random.Random(seed)
    better = 0
    for _ in range(worlds):
        total = sum(q * ((rng.random() < mid) - price) - fee for price, mid, q, fee in trades)
        better += total >= actual
    return round(better / worlds, 3)

if __name__ == "__main__":
    trades = [(0.56, 0.55, 20, 0.35)] * 120
    actual = sum(20 * ((i % 100) < 61) - 20 * 0.56 - 0.35 for i in range(120))
    print(round(actual, 2), p_value(trades, actual))
