"""budget.py - a ceiling on money at risk from a simple household view."""
def ceiling(income, fixed, debt, saving, living, share=0.1):
    spare = income - fixed - debt - saving - living
    return max(0, round(spare * share, 2))

if __name__ == "__main__":
    print(ceiling(4200, 1800, 300, 500, 1100))
    print(ceiling(3000, 1900, 400, 200, 600))
