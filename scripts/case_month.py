"""case_month.py - walk a month of results and show when the stop fired."""
days = {3: 22, 6: 12, 9: 7, 11: -38, 14: -33, 16: -28, 19: -46, 21: 60}
total = 0
for d, x in sorted(days.items()):
    total += x
    mark = "  STOP" if total <= -100 else ""
    print(f"March {d:2d}: {x:+4d}  running {total:+5d}{mark}")
