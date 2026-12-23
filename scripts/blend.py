"""blend.py - shrink an estimate toward the market price."""
def blend(mine, market, weight=0.3):
    return round(weight * mine + (1 - weight) * market, 4)

if __name__ == "__main__":
    for w in (0.2, 0.5, 1.0):
        print(w, blend(0.75, 0.60, w))
