"""streak.py - bankroll left after a run of total losses."""
def left(fraction, losses):
    return round((1 - fraction) ** losses, 3)

def longest_likely(p_loss, trades):
    import math
    return round(math.log(trades) / -math.log(p_loss), 1)

if __name__ == "__main__":
    for f in (0.02, 0.05, 0.20):
        print(f, left(f, 10))
    print(longest_likely(0.5, 500))
