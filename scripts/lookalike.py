"""lookalike.py - flag an address that is close to, but not, a known one."""
import difflib

def judge(host, known):
    if host in known:
        return "known"
    near = difflib.get_close_matches(host, known, n=1, cutoff=0.8)
    return f"suspicious: resembles {near[0]}" if near else "unknown"

if __name__ == "__main__":
    known = ["example-exchange.com"]
    for host in ["example-exchange.com", "examp1e-exchange.com", "unrelated.org"]:
        print(host, "->", judge(host, known))
