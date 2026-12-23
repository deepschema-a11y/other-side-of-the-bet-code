"""calibration.py - how often each probability band comes true."""
def table(pairs, width=0.1):
    bands = {}
    for p, y in pairs:
        k = min(int(p / width), int(1 / width) - 1)
        bands.setdefault(k, []).append((p, y))
    return [(round(k * width, 1), len(v), round(sum(p for p, _ in v) / len(v), 2),
             round(sum(y for _, y in v) / len(v), 2)) for k, v in sorted(bands.items())]

if __name__ == "__main__":
    import random
    rng = random.Random(3)
    data = []
    for _ in range(400):
        said = rng.random()
        truth = 0.5 + (said - 0.5) * 0.7
        data.append((said, int(rng.random() < truth)))
    for row in table(data):
        print(row)
