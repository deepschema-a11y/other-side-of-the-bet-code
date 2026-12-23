"""compare_venues.py - total cost of one trade under different fee rules."""
import math

def curve(rate):
    return lambda c, p: math.ceil(round(rate * c * p * (1 - p) * 100, 6)) / 100

def flat(per_contract):
    return lambda c, p: c * per_contract

VENUES = {"curve 0.07": curve(0.07), "curve 0.05": curve(0.05), "flat 2c": flat(0.02)}

if __name__ == "__main__":
    for price in (0.08, 0.50, 0.92):
        print(price, {name: round(rule(200, price), 2) for name, rule in VENUES.items()})
