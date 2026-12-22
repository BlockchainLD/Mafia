"""Manhattan's arc and the land market: variants on seeds 1-4. Saves econ_out/v2/man_arc.json."""
import sys, json, time
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
sys.path.insert(0, _ROOT + '/scripts/econ2')
from report2 import run_many
OUT = _ROOT + '/econ_out/v2/man_arc.json'
V = {'steel_0.2': dict(war_steel_cut=0.2),
     'land_0.02': dict(land_market=True, land_rate=0.02),
     'land_0.04': dict(land_market=True, land_rate=0.04),
     'land_0.04_steel_0.2': dict(land_market=True, land_rate=0.04, war_steel_cut=0.2)}
if __name__ == '__main__':
    t0 = time.time(); res = {}
    for k, v in V.items():
        res[k] = run_many([1, 2, 3, 4], pv=v)
        print(k, 'done %.0f s' % (time.time() - t0), flush=True)
    json.dump(res, open(OUT, 'w'), default=str)
