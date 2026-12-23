"""yearly_toll.py - expected cost of a year's trading with no edge."""
def toll(trades_per_week, contracts, price, spread, k=0.07, weeks=50):
    per = contracts * (k * price * (1 - price) + spread / 2)
    return round(per * trades_per_week * weeks, 2)

if __name__ == "__main__":
    for n in (2, 10, 40):
        print(n, toll(n, 50, 0.5, 0.02))
