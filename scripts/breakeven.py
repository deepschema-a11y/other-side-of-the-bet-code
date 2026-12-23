"""breakeven.py - the win rate or price move needed to break even."""
def fee_each(p, k=0.07):
    return k * p * (1 - p)

def hold(ask):
    return ask + fee_each(ask)

def exit_bid(ask, k=0.07):
    """smallest selling bid that recovers purchase price and both fees"""
    target = hold(ask)
    bid = ask
    while bid < 0.999 and bid - fee_each(bid, k) < target:
        bid += 0.001
    return round(bid, 3)

if __name__ == "__main__":
    for ask in (0.10, 0.50, 0.90):
        print(ask, "hold needs", round(hold(ask), 4), "sale needs bid", exit_bid(ask))
