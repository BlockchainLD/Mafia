"""Citizens' plots at full zoning in Manhattan only (small lots elsewhere), with the war taking four fifths of the
steel, at 2% and 3% a quarter, 16 seeds, money-man fix on. Saves econ_out/v2/arc16b.json."""
import sys, json, time
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
sys.path.insert(0, _ROOT + '/scripts/econ2')
from report2 import run_many
OUT = _ROOT + '/econ_out/v2/arc16b.json'
S = list(range(1, 17))
if __name__ == '__main__':
    t0 = time.time(); res = {}
    for r in (0.02, 0.03):
        k = 'manfull_%.2f_steel_0.2' % r
        res[k] = run_many(S, pv=dict(land_market=True, land_rate=r, market_small=True, market_full_manhattan=True, war_steel_cut=0.2))
        print('%s done %.0f s' % (k, time.time() - t0), flush=True)
        json.dump(res, open(OUT, 'w'), default=str)
    print('all done', flush=True)
