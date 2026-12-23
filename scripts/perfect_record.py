"""perfect_record.py - how many recipients see only winning tips."""
def remaining(audience, rounds):
    return [audience // 2 ** r for r in range(rounds + 1)]

if __name__ == "__main__":
    print(remaining(32000, 5))
