"""quoting.py - a toy quoter against a mix of noise and informed orders."""
import random

def run(steps=20000, half=0.015, informed=0.1, jump=0.08, seed=2):
    """average result per fill: informed orders arrive just before a jump"""
    rng = random.Random(seed)
    total = 0.0
    for _ in range(steps):
        total += half - (jump if rng.random() < informed else 0.0)
    return round(100 * total / steps, 2)

if __name__ == "__main__":
    for share in (0.0, 0.1, 0.3):
        print(share, run(informed=share), "cents per fill")
