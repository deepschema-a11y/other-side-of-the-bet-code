"""cross.py - a two-venue pair after every cost."""
import math

def fee(c, p, k):
    return math.ceil(round(k * c * p * (1 - p) * 100, 6)) / 100

def pair(qty, yes, no, k_yes=0.07, k_no=0.07, transfer=0.0):
    cost = qty * (yes + no) + fee(qty, yes, k_yes) + fee(qty, no, k_no) + transfer
    return round(qty - cost, 2)

if __name__ == "__main__":
    print(pair(100, 0.55, 0.41))
    print(pair(100, 0.55, 0.41, transfer=2.0))
    print(pair(100, 0.55, 0.43))
