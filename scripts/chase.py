"""chase.py - flag stake increases that follow losses."""
def chasing(trades, factor=1.5):
    flagged = []
    for prev, now in zip(trades, trades[1:]):
        if prev["result"] < 0 and now["stake"] > factor * prev["stake"]:
            flagged.append(now["id"])
    return flagged

if __name__ == "__main__":
    log = [{"id": 1, "stake": 20, "result": -20}, {"id": 2, "stake": 45, "result": -45},
           {"id": 3, "stake": 100, "result": 30}, {"id": 4, "stake": 30, "result": -30}]
    print(chasing(log))
