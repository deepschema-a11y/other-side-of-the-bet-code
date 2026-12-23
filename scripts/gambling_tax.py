"""gambling_tax.py - taxable income from wins and losses under the 90 percent limit."""
def taxable(wins, losses, itemise=True, share=0.90):
    deduction = min(losses * share, wins) if itemise else 0.0
    return round(wins - deduction, 2)

if __name__ == "__main__":
    print(taxable(10000, 10000))
    print(taxable(10000, 10000, itemise=False))
