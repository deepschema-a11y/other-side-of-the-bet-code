"""case_weather.py - which ranges clear their own cost, if any."""
mine = {"73-74": 0.08, "75-76": 0.20, "77-78": 0.36, "79-80": 0.26, "other": 0.10}
asks = {"73-74": 0.06, "75-76": 0.19, "77-78": 0.45, "79-80": 0.30, "other": 0.08}
for k, p in asks.items():
    cost = p + 0.07 * p * (1 - p)
    print(f"{k}: mine {mine[k]:.2f} cost {cost:.3f} margin {mine[k] - cost:+.3f}")
print("sum of asks", round(sum(asks.values()), 2))
