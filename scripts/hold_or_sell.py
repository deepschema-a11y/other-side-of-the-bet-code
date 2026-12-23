"""hold_or_sell.py - compare selling now with holding to settlement."""
def choose(q, bid, k=0.07):
    sell = bid - k * bid * (1 - bid)
    return ("sell" if sell > q else "hold"), round(sell - q, 4)

if __name__ == "__main__":
    print(choose(q=0.70, bid=0.80))
    print(choose(q=0.70, bid=0.55))
