"""longshot.py - what a cheap contract costs if its true chance is lower."""
def mean_return(price, fee, true_chance):
    cost = price + fee
    return round(true_chance / cost - 1, 3)

if __name__ == "__main__":
    for chance in (0.05, 0.03, 0.02):
        print(chance, mean_return(0.05, 0.0034, chance))
