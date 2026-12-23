"""case_partner.py - the three lines that answer the question."""
deposits, withdrawals, balances = [300, 200, 200], [150], [362]
result = sum(withdrawals) + sum(balances) - sum(deposits)
print(f"in {sum(deposits)}, out and held {sum(withdrawals) + sum(balances)}, result {result:+}")
