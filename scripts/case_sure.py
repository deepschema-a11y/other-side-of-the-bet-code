"""case_sure.py - how sure a near-sure thing has to be."""
ask = 0.97
fee = 0.07 * ask * (1 - ask)
cost = ask + fee
print("break-even", round(cost, 4), "wins erased by one loss", round(cost / (1 - cost), 1))
for q in (0.999, 0.98, 0.96):
    print(q, "average per 100 contracts", round(100 * (q - cost), 2))
