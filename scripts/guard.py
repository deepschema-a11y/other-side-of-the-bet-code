"""guard.py - refuse automated orders that break limits."""
class Guard:
    def __init__(self, per_order, per_day):
        self.per_order, self.per_day, self.used = per_order, per_day, 0.0

    def allow(self, at_risk):
        if at_risk > self.per_order or self.used + at_risk > self.per_day:
            return False
        self.used += at_risk
        return True

if __name__ == "__main__":
    g = Guard(per_order=20, per_day=50)
    print([g.allow(x) for x in (15, 25, 20, 20)])
