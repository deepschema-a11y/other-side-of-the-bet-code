"""recover.py - gain needed to get back after a loss."""
def needed(loss):
    return round(loss / (1 - loss), 3)

if __name__ == "__main__":
    for loss in (0.1, 0.25, 0.5, 0.8):
        print(f"lose {loss:.0%}, need {needed(loss):.0%}")
