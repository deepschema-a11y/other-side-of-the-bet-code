"""truth.py - result measured from money moved, not from remembered trades."""
def true_result(deposits, withdrawals, balances):
    return round(sum(withdrawals) + sum(balances) - sum(deposits), 2)

if __name__ == "__main__":
    print(true_result(deposits=[200, 150, 100], withdrawals=[120], balances=[210.40]))
