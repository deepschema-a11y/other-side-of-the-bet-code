"""range_check.py - trade only if the whole honest range clears the cost."""
def verdict(low, high, ask_yes, ask_no, k=0.07):
    yes_cost = ask_yes + k * ask_yes * (1 - ask_yes)
    no_cost = ask_no + k * ask_no * (1 - ask_no)
    if low > yes_cost:
        return "yes side clears"
    if 1 - high > no_cost:
        return "no side clears"
    return "no trade"

if __name__ == "__main__":
    print(verdict(0.45, 0.70, 0.55, 0.47))
    print(verdict(0.68, 0.78, 0.55, 0.47))
