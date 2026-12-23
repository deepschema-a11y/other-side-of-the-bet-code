"""combine.py - both, either and neither for independent events."""
def combine(a, b):
    both = a * b
    neither = (1 - a) * (1 - b)
    return {"both": round(both, 3), "at_least_one": round(1 - neither, 3), "neither": round(neither, 3)}

if __name__ == "__main__":
    print(combine(0.6, 0.6))
