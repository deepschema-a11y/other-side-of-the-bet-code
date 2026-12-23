"""fee.py - trading fee of the form coefficient x C x P x (1 - P), rounded up."""
import math

def fee(contracts, price, coefficient=0.07, multiplier=1.0):
    raw = multiplier * coefficient * contracts * price * (1 - price)
    return math.ceil(round(raw * 100, 6)) / 100

if __name__ == "__main__":
    for price in (0.05, 0.20, 0.50, 0.80, 0.95):
        f = fee(100, price)
        print(f"price {price:.2f}: fee {f:.2f}, {f / (100 * price):.2%} of the money put in")
