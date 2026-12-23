"""rule_check.py - questions to answer before trusting a market's title."""
QUESTIONS = ["source", "deadline", "postponed", "cancelled", "revision", "tie"]

def unanswered(notes):
    return [q for q in QUESTIONS if not notes.get(q)]

if __name__ == "__main__":
    print(unanswered({"source": "official release", "deadline": "17 Dec 2pm"}))
