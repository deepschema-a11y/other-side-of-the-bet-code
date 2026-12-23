"""maker_value.py - expected value of a resting bid with adverse selection."""
def expected(bid, p_if_quiet, p_if_news, share_news):
    value = (1 - share_news) * p_if_quiet + share_news * p_if_news
    return round(value - bid, 4)

if __name__ == "__main__":
    print(expected(0.60, p_if_quiet=0.63, p_if_news=0.45, share_news=0.0))
    print(expected(0.60, p_if_quiet=0.63, p_if_news=0.45, share_news=0.3))
