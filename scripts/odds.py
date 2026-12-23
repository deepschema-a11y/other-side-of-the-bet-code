"""odds.py - convert between American odds, decimal odds and probability."""
def from_american(a):
    return 100 / (a + 100) if a > 0 else -a / (-a + 100)

def to_decimal(p):
    return round(1 / p, 3)

def strip_margin(probs):
    total = sum(probs)
    return [round(p / total, 4) for p in probs], round(total - 1, 4)

if __name__ == "__main__":
    two = [from_american(-150), from_american(+130)]
    print([round(x, 4) for x in two])
    print(strip_margin(two))
    print(to_decimal(0.62))
