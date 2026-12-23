"""round_trip.py - cost of buying and immediately selling."""
import math

def fee(c, p, k=0.07):
    return math.ceil(round(k * c * p * (1 - p) * 100, 6)) / 100

def round_trip(contracts, bid, ask):
    cost = contracts * ask + fee(contracts, ask)
    back = contracts * bid - fee(contracts, bid)
    return round(cost - back, 2), round((cost - back) / cost, 4)

if __name__ == "__main__":
    print(round_trip(100, 0.60, 0.63))
    print(round_trip(100, 0.60, 0.61))
    print(round_trip(100, 0.04, 0.06))
