"""poll_to_chance.py - why 52 percent support is not a 52 percent chance."""
from statistics import NormalDist

def chance(share, error_sd):
    return round(1 - NormalDist(share, error_sd).cdf(50), 3)

if __name__ == "__main__":
    for sd in (2, 4, 6):
        print(f"error {sd} points: {chance(52, sd):.0%}")
