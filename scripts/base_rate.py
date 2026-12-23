"""base_rate.py - frequency with an honest range, for a few past cases."""
import math

def rate(hits, cases, z=1.96):
    p = (hits + z * z / 2) / (cases + z * z)
    half = z * math.sqrt(p * (1 - p) / (cases + z * z))
    return round(hits / cases, 3), round(max(0, p - half), 3), round(min(1, p + half), 3)

if __name__ == "__main__":
    for hits, cases in [(7, 10), (70, 100), (2, 15)]:
        print(f"{hits}/{cases}:", rate(hits, cases))
