"""turnover.py - toll of repeated in-play trades on one game."""
def toll(trades, contracts=50, price=0.5, spread=0.02, k=0.07):
    return round(trades * contracts * (k * price * (1 - price) + spread / 2), 2)

if __name__ == "__main__":
    for n in (1, 4, 12):
        print(n, "trades on one game:", toll(n))
