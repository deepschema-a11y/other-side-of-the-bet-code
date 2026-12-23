"""rapid.py - expected loss from repeating a near coin toss."""
def expected(stake, rounds, price=0.50, half_spread=0.005, k=0.07):
    cost = price + half_spread + k * price * (1 - price)
    per = stake * (0.5 / cost - 1)
    return round(per * rounds, 2)

if __name__ == "__main__":
    for rounds in (1, 20, 200):
        print(rounds, expected(10, rounds))
