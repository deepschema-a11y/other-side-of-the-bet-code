"""case_credit.py - credit, toll and the trades needed to unlock it."""
credit, volume, toll_rate, typical_trade = 25, 250, 0.05, 8
print("expected value", round(credit - volume * toll_rate, 2))
print("trades needed", round(volume / typical_trade))
