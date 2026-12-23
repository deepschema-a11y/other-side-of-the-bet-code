"""case_rules.py - cost of reading the rules after buying."""
qty = 50
paid = qty * 0.35 + 0.80
got = qty * 0.31 - 0.75
print(f"paid {paid:.2f}, recovered {got:.2f}, lesson cost {paid - got:.2f}")
