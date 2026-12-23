"""implied.py - probabilities implied by the two sides of a market."""
def implied(yes_ask, no_ask):
    total = yes_ask + no_ask
    return round(yes_ask / total, 4), round(total - 1, 4)

if __name__ == "__main__":
    for yes, no in [(0.62, 0.40), (0.07, 0.95)]:
        p, excess = implied(yes, no)
        print(f"yes {yes} no {no}: about {p:.1%}, excess over a dollar {excess:.2f}")
