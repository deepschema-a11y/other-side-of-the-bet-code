"""size.py - contracts allowed under a fixed fraction of bankroll."""
import math

def contracts(bankroll, fraction, price, k=0.07):
    per = price + k * price * (1 - price)
    return math.floor(bankroll * fraction / per)

if __name__ == "__main__":
    for price in (0.08, 0.50, 0.92):
        print(price, contracts(1000, 0.02, price))
