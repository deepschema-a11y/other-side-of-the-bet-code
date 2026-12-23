"""chain.py - chance that every step happens, each given the ones before."""
def chain(steps):
    total = 1.0
    out = []
    for name, p in steps:
        total *= p
        out.append((name, p, round(total, 3)))
    return out

if __name__ == "__main__":
    for row in chain([("talks go on", 0.8), ("price agreed", 0.6),
                      ("boards approve", 0.9), ("no upset", 0.9)]):
        print(row)
