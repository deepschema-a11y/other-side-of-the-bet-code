"""pool.py - what is left for traders after the exchange takes its fee."""
def pool(total_in, rounds, fee_share=0.02):
    money = float(total_in)
    history = [round(money, 1)]
    for _ in range(rounds):
        money *= 1 - fee_share
        history.append(round(money, 1))
    return history

if __name__ == "__main__":
    h = pool(1000, 50)
    print(h[0], h[10], h[25], h[50])
