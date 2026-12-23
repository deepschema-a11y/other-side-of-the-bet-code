"""concentration.py - how much of the profit comes from the best few trades."""
def share_from_top(pnls, k=3):
    total = sum(pnls)
    best = sum(sorted(pnls, reverse=True)[:k])
    return None if total <= 0 else round(best / total, 2)

if __name__ == "__main__":
    print(share_from_top([97, 4, -6, 3, -8, 5, -4, 2]))
    print(share_from_top([8, 7, 9, -5, 6, -4, 7, 5]))
