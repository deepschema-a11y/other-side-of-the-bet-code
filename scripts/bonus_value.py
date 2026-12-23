"""bonus_value.py - a credit after the tolls of its conditions."""
def value(credit, required_volume, fee_rate=0.035, spread_rate=0.015):
    return round(credit - required_volume * (fee_rate + spread_rate), 2)

if __name__ == "__main__":
    for volume in (25, 250, 1000):
        print(volume, value(25, volume))
