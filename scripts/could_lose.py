"""could_lose.py - say the whole bet out loud before pressing the button."""
def sentence(stake, price):
    qty = int(stake / price)
    return (f"You pay {qty * price:.2f}. You win {qty * (1 - price):.2f} if right. "
            f"You lose {qty * price:.2f} if wrong. The price implies about {price:.0%} right.")

if __name__ == "__main__":
    print(sentence(20, 0.08))
