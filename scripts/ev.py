"""ev.py - expected value and spread of outcomes for one contract."""
import math

def ev(q, price, fee):
    cost = price + fee
    mean = q - cost
    sd = math.sqrt(q * (1 - q))
    return round(mean, 4), round(sd, 4)

if __name__ == "__main__":
    for q in (0.50, 0.55, 0.70):
        print(q, ev(q, 0.50, 0.0175))
