"""update.py - Bayes' rule in odds form."""
def update(prior, if_true, if_false):
    odds = prior / (1 - prior) * (if_true / if_false)
    return round(odds / (1 + odds), 3)

if __name__ == "__main__":
    print("rumour of talks ", update(0.20, 0.5, 0.4))
    print("filing published", update(0.20, 0.7, 0.05))
    print("denial issued   ", update(0.20, 0.3, 0.5))
