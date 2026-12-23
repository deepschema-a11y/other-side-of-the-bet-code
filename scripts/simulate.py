"""simulate.py - outcomes for many imaginary traders under one rule."""
import random

def run(q, price, fraction, trades=300, people=2000, seed=1):
    rng = random.Random(seed)
    cost = price + 0.07 * price * (1 - price)
    ends = []
    for _ in range(people):
        money = 1.0
        for _ in range(trades):
            stake = money * fraction
            money += stake * (1 / cost - 1) if rng.random() < q else -stake
        ends.append(money)
    ends.sort()
    return {"median": round(ends[people // 2], 3),
            "worst_5pct": round(ends[people // 20], 3),
            "share_down": round(sum(e < 1 for e in ends) / people, 3)}

if __name__ == "__main__":
    for q in (0.50, 0.53, 0.56):
        print(q, run(q, 0.50, 0.02))
