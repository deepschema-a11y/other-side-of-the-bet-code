"""book_view.py - the numbers that matter from a small order book."""
def view(bids, asks):
    best_bid, best_ask = max(p for p, _ in bids), min(p for p, _ in asks)
    return {"bid": best_bid, "ask": best_ask,
            "spread": round(best_ask - best_bid, 2),
            "mid": round((best_bid + best_ask) / 2, 3),
            "bid_size": sum(s for p, s in bids if p == best_bid),
            "ask_size": sum(s for p, s in asks if p == best_ask)}

if __name__ == "__main__":
    print(view([(0.60, 25), (0.59, 80), (0.55, 200)], [(0.63, 40), (0.64, 60), (0.67, 100)]))
