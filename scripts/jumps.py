"""jumps.py - flag sharp price moves on thin volume."""
def flags(series, move=0.08, thin=200):
    out = []
    for (t0, p0, _), (t1, p1, v1) in zip(series, series[1:]):
        if abs(p1 - p0) >= move and v1 < thin:
            out.append((t1, round(p1 - p0, 3), v1))
    return out

if __name__ == "__main__":
    print(flags([("09:00", 0.31, 900), ("09:05", 0.32, 700), ("09:10", 0.46, 90), ("09:15", 0.44, 150)]))
