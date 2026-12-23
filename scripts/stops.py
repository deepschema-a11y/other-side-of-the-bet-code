"""stops.py - which stopping rules have been hit."""
def check(today_loss, month_loss, balance, peak, limits):
    hit = []
    if today_loss >= limits["day"]:
        hit.append("day")
    if month_loss >= limits["month"]:
        hit.append("month")
    if peak > 0 and (peak - balance) / peak >= limits["drawdown"]:
        hit.append("drawdown")
    return hit

if __name__ == "__main__":
    rules = {"day": 30, "month": 100, "drawdown": 0.2}
    print(check(35, 60, 870, 1000, rules))
    print(check(0, 120, 780, 1000, rules))
