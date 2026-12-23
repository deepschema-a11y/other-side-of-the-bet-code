"""hourly.py - result per hour spent."""
def per_hour(net_result, hours):
    return None if hours == 0 else round(net_result / hours, 2)

if __name__ == "__main__":
    print(per_hour(120.0, 6 * 26))
    print(per_hour(-188.0, 5 * 40))
