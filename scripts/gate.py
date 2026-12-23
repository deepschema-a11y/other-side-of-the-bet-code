"""gate.py - check one intended order against your own rules."""
import math

RULES = {"cap_market": 20, "cap_theme": 60, "stop_month": 100,
         "margin": 0.04, "weight": 0.3, "hours": (19, 21)}

def fee(c, p, k=0.07):
    return math.ceil(round(k * c * p * (1 - p) * 100, 6)) / 100

def gate(order, state, rules=RULES):
    reasons = []
    for field in ("rule_sentence", "why_they_sell", "exit"):
        if not order.get(field):
            reasons.append(f"missing {field}")
    q = rules["weight"] * order["mine"] + (1 - rules["weight"]) * order["mid"]
    cost = order["qty"] * order["ask"] + fee(order["qty"], order["ask"])
    per = cost / order["qty"]
    if q - per < rules["margin"]:
        reasons.append(f"margin {q - per:+.3f} below {rules['margin']}")
    if cost > rules["cap_market"]:
        reasons.append(f"market cap: {cost:.2f}")
    if state["theme"].get(order["theme"], 0) + cost > rules["cap_theme"]:
        reasons.append("theme cap")
    if state["month_loss"] >= rules["stop_month"]:
        reasons.append("monthly stop")
    lo, hi = rules["hours"]
    if not lo <= order["hour"] < hi:
        reasons.append("outside hours")
    return (not reasons), reasons

if __name__ == "__main__":
    order = {"rule_sentence": "cut announced at the scheduled meeting",
             "why_they_sell": "hedger", "exit": "sell if estimate under price",
             "mine": 0.70, "mid": 0.815, "ask": 0.19, "qty": 50,
             "theme": "rates", "hour": 23}
    order["mine"], order["mid"] = 1 - order["mine"], 1 - order["mid"]
    print(gate(order, {"theme": {"rates": 0}, "month_loss": 40}))
