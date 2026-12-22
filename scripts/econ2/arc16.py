"""Manhattan's arc and the land market on 16 seeds, money-man fix on: base, the war taking four fifths of the steel,
and small-lot land markets at 2%, 3% and 4% a quarter with it. Saves econ_out/v2/arc16.json."""
import sys, json, time
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
sys.path.insert(0, _ROOT + '/scripts/econ2')
from report2 import run_many
OUT = _ROOT + '/econ_out/v2/arc16.json'
S = list(range(1, 17))
V = [('base', {}), ('steel_0.2', dict(war_steel_cut=0.2))] + [
    ('small_%.2f_steel_0.2' % r, dict(land_market=True, land_rate=r, market_small=True, war_steel_cut=0.2)) for r in (0.02, 0.03, 0.04)]
if __name__ == '__main__':
    t0 = time.time(); res = {}
    for k, pv in V:
        res[k] = run_many(S, pv=pv)
        print('%s done %.0f s' % (k, time.time() - t0), flush=True)
        json.dump(res, open(OUT, 'w'), default=str)
    print('all done', flush=True)
