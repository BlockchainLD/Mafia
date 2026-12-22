"""How many of the 25 first city plots (the mid-1931 release) are held at the end of Act I, and how many city plots
are held by 1999, in the recommended configuration. Usage: python3 -I first_plots.py seed [seed ...]"""
import sys
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
sys.path.insert(0, _ROOT + '/scripts/econ2')
from city2 import City2
from nbhd import PLOT_OPENS
PV = dict(land_market=True, land_rate=0.02, market_small=True, market_full_manhattan=True, war_steel_cut=0.2)
for s in map(int, sys.argv[1:]):
    c = City2(seed=s, pv=PV)
    c.run(1934.0)
    first = sum(1 for n, ps in c.plots.items() if ps and ps[0]['owner'] is not None)
    rival_first = sum(1 for n, ps in c.plots.items() if ps and ps[0]['owner'] not in (None, c.holder[n]))
    c.run(1999.99)
    city = sum(1 for n, ps in c.plots.items() for i, p in enumerate(ps) if i < len(PLOT_OPENS) and p['owner'] is not None)
    print(f'seed {s}: first plots held by 1934 {first} of 25 ({rival_first} by rivals); city plots held by 1999 {city} of 100')
