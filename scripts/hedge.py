"""hedge.py - result of a weather hedge in both cases."""
import math

def hedge(loss_if_event, price, k=0.07):
    qty = loss_if_event
    fee = math.ceil(round(k * qty * price * (1 - price) * 100, 6)) / 100
    premium = qty * price + fee
    return {"premium": round(premium, 2),
            "rain": round(-loss_if_event + qty - premium, 2),
            "dry": round(-premium, 2)}

if __name__ == "__main__":
    print(hedge(900, 0.25))
