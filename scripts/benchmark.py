"""benchmark.py - trading result beside a safe alternative."""
def compare(start, trading_end, safe_rate, years=1.0):
    safe_end = round(start * (1 + safe_rate) ** years, 2)
    return {"trading": trading_end, "safe": safe_end,
            "difference": round(trading_end - safe_end, 2)}

if __name__ == "__main__":
    print(compare(1000, 1040, safe_rate=0.04))
    print(compare(1000, 1040, safe_rate=0.22))
