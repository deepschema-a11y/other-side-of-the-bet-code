"""lucky.py - how many of N coin flippers look brilliant by chance."""
from math import comb

def at_least(wins, trials, p=0.5):
    return sum(comb(trials, k) * p**k * (1 - p)**(trials - k) for k in range(wins, trials + 1))

if __name__ == "__main__":
    traders = 100_000
    share = at_least(32, 50)
    print(f"{share:.2%} win 32 or more of 50: about {round(traders * share)} traders")
