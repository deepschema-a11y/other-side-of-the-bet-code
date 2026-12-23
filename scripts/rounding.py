"""rounding.py - chance that a reported, rounded figure clears a threshold."""
from statistics import NormalDist

def chance_above(forecast, error_sd, threshold, step=0.1):
    cut = threshold + step / 2
    return round(1 - NormalDist(forecast, error_sd).cdf(cut), 3)

if __name__ == "__main__":
    for forecast in (2.95, 3.04, 3.12):
        print(forecast, chance_above(forecast, 0.08, 3.0))
