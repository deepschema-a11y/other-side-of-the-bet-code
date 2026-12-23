"""walk_book.py - average price paid for an order that eats several levels."""
def walk(asks, want):
    cost, got = 0.0, 0
    for price, size in sorted(asks):
        take = min(size, want - got)
        cost += take * price
        got += take
        if got == want:
            break
    return got, round(cost / got, 4) if got else None

if __name__ == "__main__":
    book = [(0.63, 40), (0.64, 60), (0.67, 100), (0.75, 500)]
    for size in (20, 100, 400):
        print(size, walk(book, size))
