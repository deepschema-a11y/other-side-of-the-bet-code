"""case_rate.py - the arithmetic of the No trade in case one."""
mine, market, weight = 0.70, 0.815, 0.30
blended = weight * mine + (1 - weight) * market
ask_no = 0.19
fee = 0.07 * ask_no * (1 - ask_no)
print(f"blended Yes {blended:.3f}, value of No {1 - blended:.3f}")
print(f"cost of No {ask_no + fee:.4f}, margin {(1 - blended) - (ask_no + fee):.4f}")
