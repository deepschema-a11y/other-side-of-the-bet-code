"""needed.py - trades needed before an edge stands out from luck."""
import math

def trades_needed(edge, price=0.5, z=1.96):
    q = price + edge
    return math.ceil((z ** 2) * q * (1 - q) / edge ** 2)

if __name__ == "__main__":
    for edge in (0.10, 0.05, 0.03, 0.01):
        print(edge, trades_needed(edge))
