"""scenarios.py - list what a rule says happens in each case."""
CASES = {
    "open and announced 20 June": "Yes",
    "opens 29 June, announced 1 July": "unclear, likely No",
    "two stations open in June": "unclear",
    "officials ride, public waits until July": "No",
    "opening date announced for August": "No",
}

if __name__ == "__main__":
    for case, outcome in CASES.items():
        print(f"{case:42s} {outcome}")
    unclear = sum("unclear" in o for o in CASES.values())
    print("unclear cases:", unclear)
