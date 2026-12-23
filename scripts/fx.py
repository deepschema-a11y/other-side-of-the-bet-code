"""fx.py - result in home currency after conversion charges."""
def home_result(stake_home, rate_in, trade_return, rate_out, charge=0.01):
    dollars = stake_home * (1 - charge) / rate_in
    end = dollars * (1 + trade_return) * rate_out * (1 - charge)
    return round(end - stake_home, 2)

if __name__ == "__main__":
    print(home_result(1000, rate_in=85.0, trade_return=0.03, rate_out=85.0))
    print(home_result(1000, rate_in=85.0, trade_return=0.03, rate_out=83.0))
