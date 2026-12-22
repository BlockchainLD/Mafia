"""Confirm the recommended set on 8 seeds: the land market at 2% a quarter, alone and with the war taking four fifths
of Manhattan's steel. Seeds 1-4 of land_0.02 are already in man_arc.json; this runs 5-8 for it and 1-8 for the pair."""
import sys, json, time
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
sys.path.insert(0, _ROOT + '/scripts/econ2')
from report2 import run_many
OUT = _ROOT + '/econ_out/v2/man_arc8.json'
if __name__ == '__main__':
    t0 = time.time(); res = {}
    res['land_0.02_s5_8'] = run_many([5, 6, 7, 8], pv=dict(land_market=True, land_rate=0.02))
    print('land 5-8 done %.0f s' % (time.time() - t0), flush=True)
    res['land_0.02_steel_0.2'] = run_many([1, 2, 3, 4, 5, 6, 7, 8], pv=dict(land_market=True, land_rate=0.02, war_steel_cut=0.2))
    print('pair done %.0f s' % (time.time() - t0), flush=True)
    res['steel_0.2_s5_8'] = run_many([5, 6, 7, 8], pv=dict(war_steel_cut=0.2))
    print('steel 5-8 done %.0f s' % (time.time() - t0), flush=True)
    json.dump(res, open(OUT, 'w'), default=str)
