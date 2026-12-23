"""annualise.py - yearly equivalent of a return earned over some days."""
def annualised(price, fee_per_contract, days):
    gross = 1 / (price + fee_per_contract)
    return gross ** (365 / days) - 1

if __name__ == "__main__":
    for days in (7, 90, 365):
        print(days, f"{annualised(0.95, 0.0034, days):.1%}")
