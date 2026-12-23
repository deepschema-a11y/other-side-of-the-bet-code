"""year.py - running result, fees and deposits over Jordan's year."""
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
net = [-6, 4, -104, -11, 9, -3, -14, 12, 7, -36, -8, 5]
fees = [5, 3, 18, 4, 4, 3, 3, 4, 5, 9, 4, 3]
total = paid = 0
for m, n, f in zip(months, net, fees):
    total += n
    paid += f
    print(f"{m}: month {n:+4d}  year {total:+5d}  fees so far {paid}")
