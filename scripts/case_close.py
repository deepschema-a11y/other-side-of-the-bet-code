"""case_close.py - selling into a forced market against holding."""
qty, cost, q, bid = 60, 19.0, 0.55, 0.41
sell = qty * (bid - 0.07 * bid * (1 - bid))
hold = qty * q
print(f"sell now {sell:.2f}, result {sell - cost:+.2f}")
print(f"hold, average {hold:.2f}, result {hold - cost:+.2f}, range {-cost:+.2f} to {qty - cost:+.2f}")
