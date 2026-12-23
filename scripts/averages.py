"""averages.py - one set of traders, two honest averages."""
def summarise(traders):
    staked = sum(s for s, _ in traders)
    per_dollar = sum(s * r for s, r in traders) / staked
    per_person = sum(r for _, r in traders) / len(traders)
    return {"per_dollar": round(per_dollar, 3), "per_person": round(per_person, 3)}

if __name__ == "__main__":
    print(summarise([(100000, 0.02)] + [(100, -0.20)] * 99))
