"""What v4's building levels cost against what they add (the report's §15): seeds 1 to 4 of the configuration 'v4'
to 1999, with build() wrapped to sum each purchase by kind. The wrapper only counts, so each run ends on the
batch's state, checked against econ_out/v4/v4.json when that file is there.

    python3 -I -B levels4.py
"""
import os, sys, json, multiprocessing as mp
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the repository's root, two folders above this file
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, _ROOT + '/scripts/econ2')
sys.path.insert(0, _ROOT + '/scripts/econ')
BATCH = _ROOT + '/econ_out/v4/v4.json'

def go(seed):
    import harness4 as H
    from city2 import FAM
    c = H.make('v4', seed)
    spent, orig = {}, c.build
    def build(F, mats, price, rec, what):
        ok = orig(F, mats, price, rec, what)
        if ok: spent[what] = spent.get(what, 0.0) + price
        return ok
    c.build = build
    c.run(1999.99)
    added = sum(c.m3[f].get('shops: levels', 0) + c.m3[f].get('production: levels', 0) for f in FAM)
    same = None
    if os.path.exists(BATCH): same = H.hash_any(c) == json.load(open(BATCH))[seed - 1]['hash_end']
    return seed, {k: round(v / 1e6, 2) for k, v in spent.items()}, round(added / 1e6, 2), same

if __name__ == '__main__':
    with mp.Pool(4) as p:
        for seed, spent, added, same in p.map(go, [1, 2, 3, 4]):
            print('seed', seed, '| bought, $M:', spent, '| the levels add $M', added,
                  '| batch file not found' if same is None else ('| same end state as the batch' if same else '| DIFFERS from the batch'))
