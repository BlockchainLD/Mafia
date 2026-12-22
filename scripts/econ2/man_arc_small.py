"""The land market with small lots (rowhouse density, land at 0.3 of a plot), alone and with the war taking four fifths
of Manhattan's steel, on seeds 1-8. Saves econ_out/v2/man_arc_small.json."""
import sys, json, time
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
sys.path.insert(0, _ROOT + '/scripts/econ2')
from report2 import run_many
OUT = _ROOT + '/econ_out/v2/man_arc_small.json'
S8 = [1, 2, 3, 4, 5, 6, 7, 8]
if __name__ == '__main__':
    t0 = time.time(); res = {}
    res['small_0.02'] = run_many(S8, pv=dict(land_market=True, land_rate=0.02, market_small=True))
    print('small 0.02 done %.0f s' % (time.time() - t0), flush=True)
    res['small_0.02_steel_0.2'] = run_many(S8, pv=dict(land_market=True, land_rate=0.02, market_small=True, war_steel_cut=0.2))
    print('small 0.02 + steel done %.0f s' % (time.time() - t0), flush=True)
    res['small_0.04_steel_0.2'] = run_many(S8, pv=dict(land_market=True, land_rate=0.04, market_small=True, war_steel_cut=0.2))
    print('small 0.04 + steel done %.0f s' % (time.time() - t0), flush=True)
    json.dump(res, open(OUT, 'w'), default=str)
