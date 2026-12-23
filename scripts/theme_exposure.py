"""theme_exposure.py - money at risk grouped by the event it depends on."""
import collections

def by_theme(positions, bankroll):
    totals = collections.Counter()
    for p in positions:
        totals[p["theme"]] += p["at_risk"]
    return {t: round(v / bankroll, 3) for t, v in totals.items()}

def breaches(positions, bankroll, cap=0.06):
    return [t for t, share in by_theme(positions, bankroll).items() if share > cap]

if __name__ == "__main__":
    book = [{"theme": "election", "at_risk": 20}] * 5 + [{"theme": "weather", "at_risk": 20}]
    print(by_theme(book, 1000), breaches(book, 1000))
