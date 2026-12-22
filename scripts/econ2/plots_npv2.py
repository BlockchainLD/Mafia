"""The return on a plot by the year it is bought, with the v2 calibration: build what the zoning allows when it pays
back within the AI's house_payback weeks, collect rent to 1999, and value the plot and half the building at the end.
1931 dollars (real). Prints: IRR by purchase year; value at a common date (1935) of buying in each year; payback at
purchase; built at once against held empty; and the land price path."""
import sys
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
sys.path.insert(0, _ROOT + '/scripts/econ2')
from city2 import City2, PLOT_OPENS, land_index
c = City2(seed=1)
RANK = {None: 0, 'rowhouses': 1, 'walkup': 2, 'tower': 3}
PB = c.pv['house_payback']

def flows(n, t0, hold_empty_until=None, end=1999.99, i=0):
    out = [(t0, -c.plot_price(n, t0))]
    bld = None; y = t0
    while y < end:
        a = c.allowed(i, y, n)
        if a and RANK[a] > RANK[bld] and (hold_empty_until is None or y >= hold_empty_until):
            cost = c.bld_price(a, y); gain = c.rent(a, n, y) - (c.rent(bld, n, y) if bld else 0.0)
            if gain > 0 and cost / gain <= PB:
                out.append((y, -cost)); bld = a
        if bld: out.append((y, c.rent(bld, n, y)))
        y += 1 / 52
    out.append((end, c.plot_price(n, end) + (0.5 * c.bld_price(bld, end) if bld else 0.0)))
    return out

def npv(fl, r, t0): return sum(v / (1 + r) ** (y - t0) for y, v in fl)
def irr(fl, t0):
    lo, hi = -0.5, 3.0
    for _ in range(90):
        mid = (lo + hi) / 2
        if npv(fl, mid, t0) > 0: lo = mid
        else: hi = mid
    return mid

def payback(n, y):
    a = c.allowed(0, y, n); r = c.rent(a, n, y)
    return (c.plot_price(n, y) + c.bld_price(a, y)) / r if r > 0 else float('inf'), a

NBS = ['Midtown', 'Financial District', 'Lower East Side', 'East Harlem', 'Fordham', 'Riverdale', 'Bensonhurst', 'Red Hook', 'Corona', 'Long Island City',
       'Todt Hill', 'Tottenville']
YEARS = [1932, 1935, 1940, 1946, 1950, 1958, 1965, 1971, 1980]
from nbhd import NEIGHBORHOODS
names = {n[1] for n in NEIGHBORHOODS}
NBS = [n for n in NBS if n in names] or sorted(names)[:8]
H = '%-17s' % '' + ' '.join('%8d' % y for y in YEARS)
print('1. Real yearly return (IRR) on a plot bought in each year, built up as zoning allows, valued in 1999'); print(H)
for n in NBS: print('%-17s' % n + ' '.join('%7.1f%%' % (100 * irr(flows(n, y), y)) for y in YEARS))
print('\n2. Value in 1935 dollars at 5% real (NPV at a common date, 1935) of buying one plot in each year')
print('   (the largest number in a row is the best year to buy; a falling row means buy early)'); print(H)
for n in NBS: print('%-17s' % n + ' '.join('%8.0f' % npv(flows(n, y), 0.05, 1935.0) for y in YEARS))
print('\n3. NPV at 5% per $1,000 paid for the plot, valued at the purchase date'); print(H)
for n in NBS: print('%-17s' % n + ' '.join('%8.0f' % (1000 * npv(flows(n, y), 0.05, y) / c.plot_price(n, y)) for y in YEARS))
print('\n4. Payback at purchase in weeks, (plot + the building allowed) / its rent, with the building'); print(H)
for n in NBS:
    print('%-17s' % n + ' '.join('%5.0f%-3s' % (lambda p: (min(p[0], 9999), {'rowhouses': 'r', 'walkup': 'w', 'tower': 't'}[p[1]]))(payback(n, y)) for y in YEARS))
print('\n5. The plot price (1931 dollars)'); print(H)
for n in NBS: print('%-17s' % n + ' '.join('%8.0f' % c.plot_price(n, y) for y in YEARS))
print('\n6. Bought in 1935: built at once, against held empty until 1946 or 1958 (IRR; NPV at 5% in 1935)')
for n in NBS:
    a = flows(n, 1935.0); b = flows(n, 1935.0, hold_empty_until=1946.0); d = flows(n, 1935.0, hold_empty_until=1958.0)
    print('  %-17s built %5.1f%% %7.0f | empty to 1946 %5.1f%% %7.0f | empty to 1958 %5.1f%% %7.0f' % (
        n, 100 * irr(a, 1935.0), npv(a, .05, 1935.0), 100 * irr(b, 1935.0), npv(b, .05, 1935.0), 100 * irr(d, 1935.0), npv(d, .05, 1935.0)))
print('\n7. Land: what share of the return is the land itself (terminal plot value discounted at 5%, over the NPV of all inflows)')
for n in NBS:
    row = []
    for y in YEARS:
        fl = flows(n, y); inflow = sum(v / 1.05 ** (t - y) for t, v in fl[1:-1] if v > 0) + fl[-1][1] / 1.05 ** (fl[-1][0] - y)
        row.append(fl[-1][1] / 1.05 ** (fl[-1][0] - y) / inflow)
    print('%-17s' % n + ' '.join('%8.2f' % v for v in row))
