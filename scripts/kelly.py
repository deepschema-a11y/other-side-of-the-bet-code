"""kelly.py - Kelly fraction for a binary contract, with a safety multiplier."""
def kelly(q, cost, multiplier=1.0):
    return round(max(0.0, (q - cost) / (1 - cost)) * multiplier, 4)

if __name__ == "__main__":
    print(kelly(0.60, 0.5175), kelly(0.60, 0.5175, 0.25))
    print(kelly(0.52, 0.5175), kelly(0.50, 0.5175))
