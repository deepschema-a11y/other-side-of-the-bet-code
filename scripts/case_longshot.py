"""case_longshot.py - what has to be true for the 6c ticket."""
ask, bid, spend = 0.06, 0.03, 10.0
fee = 0.07 * ask * (1 - ask)
n = int(spend / (ask + fee))
print("contracts", n, "break-even chance", round(ask + fee, 4))
print("value if sold at once", round(n * (bid - 0.07 * bid * (1 - bid)), 2))
for chance in (0.02, 0.04, 0.07, 0.10):
    print(chance, "average result", round(n * (chance - ask - fee), 2))
