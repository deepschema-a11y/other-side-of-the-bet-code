"""case_resting.py - what a stale order cost."""
import math

qty, filled_at, bid = 40, 0.44, 0.05
fee = math.ceil(round(0.07 * qty * bid * (1 - bid) * 100, 6)) / 100
back = qty * bid - fee
print(f"paid {qty * filled_at:.2f}, recovered {back:.2f}, lost {qty * filled_at - back:.2f}")
