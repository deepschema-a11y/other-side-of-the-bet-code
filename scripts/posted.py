"""posted.py - what a feed shows when only winners speak."""
import random

def feed(members=200, p_win=0.45, post_win=0.6, post_loss=0.05, seed=5):
    rng = random.Random(seed)
    wins = losses = seen_w = seen_l = 0
    for _ in range(members):
        won = rng.random() < p_win
        wins += won
        losses += not won
        if rng.random() < (post_win if won else post_loss):
            seen_w += won
            seen_l += not won
    return {"real_win_share": round(wins / members, 2), "visible_win_share": round(seen_w / (seen_w + seen_l), 2)}

if __name__ == "__main__":
    print(feed())
