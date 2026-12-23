"""counterparty.py - a pre-trade note that forces the question."""
def note(market, price, mine, why_they_sell):
    if not why_they_sell.strip():
        return "No trade: no reason for the other side."
    return f"{market}: price {price:.2f}, mine {mine:.2f}, other side: {why_they_sell}"

if __name__ == "__main__":
    print(note("rate cut", 0.62, 0.70, ""))
    print(note("rate cut", 0.62, 0.70, "hedging a mortgage pipeline"))
